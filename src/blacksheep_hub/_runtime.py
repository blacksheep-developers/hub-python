"""Sending requests, retrying them safely, and checking webhooks."""

from __future__ import annotations

import hashlib
import hmac
import json
import time
import uuid
from collections.abc import Callable, Iterator, Mapping
from datetime import date, datetime
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

VERSION = "1.0.0"
BASE_URL = "https://theblacksheephub.com/api/developer/v1"


class _Unset:
    """Left out, which is not the same as ``None`` (empty this value)."""

    def __repr__(self) -> str:
        return "UNSET"


UNSET: Any = _Unset()


class HubError(Exception):
    """The API said no, or could not be reached (``status`` 0, ``code`` ``connection``)."""

    def __init__(self, message: str, *, status: int = 0, code: str = "connection",
                 field: str | None = None, request_id: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.field = field
        self.request_id = request_id


class _NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, *_args: Any, **_kwargs: Any) -> None:
        return None


def _plain(value: Any) -> Any:
    if isinstance(value, datetime):
        if value.tzinfo is None:
            raise ValueError("Give dates and times a time zone.")
        return value.isoformat()
    return value.isoformat() if isinstance(value, date) else value


def _query(value: Any) -> str:
    value = _plain(value)
    return str(value).lower() if isinstance(value, bool) else str(value)


class Http:
    def __init__(self, api_key: str, *, base_url: str = BASE_URL, timeout: float = 30,
                 max_retries: int = 2) -> None:
        if not api_key:
            raise ValueError("Pass your API key.")
        self._api_key = api_key
        self._base = base_url.rstrip("/")
        self._timeout = timeout
        self._retries = max_retries
        self._open = build_opener(_NoRedirects).open
        self._sleep: Callable[[float], None] = time.sleep

    def send(self, method: str, path: str, *, query: Mapping[str, Any] | None = None,
             body: Mapping[str, Any] | None = None, key: str | None = None) -> Any:
        asked = {k: _query(v) for k, v in (query or {}).items() if v is not None}
        url = self._base + path + (f"?{urlencode(asked)}" if asked else "")
        headers = {"Authorization": f"Bearer {self._api_key}", "Accept": "application/json",
                   "User-Agent": f"blacksheep-hub-python/{VERSION}"}
        data = None
        if body is not None:
            sent = {k: _plain(v) for k, v in body.items() if v is not UNSET}
            data, headers["Content-Type"] = json.dumps(sent).encode(), "application/json"
        if key:
            headers["Idempotency-Key"] = key
        repeatable = method in ("GET", "PATCH") or bool(key)
        tried = 0
        while True:
            last = tried >= self._retries
            request = Request(url, data=data, headers=headers, method=method)  # noqa: S310 - your base_url
            try:
                with self._open(request, timeout=self._timeout) as answer:
                    text = answer.read()
                return json.loads(text) if text else None
            except HTTPError as exc:
                with exc:
                    text = exc.read()
                after = exc.headers.get("Retry-After") or ""
                wait = int(after) if after.isdigit() else 0
                again = exc.code in (429, 503) or (repeatable and exc.code in (502, 504))
                if not again or last or wait > 60:
                    raise self._error(exc.code, text, exc.headers.get("X-Request-Id")) from None
            except (URLError, OSError) as exc:
                if last or not repeatable:
                    raise HubError("Could not reach the Black Sheep Hub.") from exc
                wait = 0
            self._sleep(wait or 0.5 * 2**tried)
            tried += 1

    @staticmethod
    def _error(status: int, text: bytes, request_id: str | None) -> HubError:
        try:
            error = json.loads(text)["error"]
        except (ValueError, KeyError, TypeError):  # not ours: a proxy's page
            error = {}
        return HubError(error.get("message") or f"The Black Sheep Hub answered {status}.",
                        status=status, code=error.get("code") or "server_error",
                        field=error.get("field"), request_id=error.get("request_id") or request_id)

    def pages(self, path: str, query: Mapping[str, Any]) -> Iterator[Any]:
        """Every row of a paged list, asking for the next page only when it is needed."""
        cursor = None
        while True:
            page = self.send("GET", path, query={**query, "cursor": cursor})
            yield from page["data"]
            cursor = page["next_cursor"]
            if not cursor:
                return


def new_key() -> str:
    return str(uuid.uuid4())


def part(value: Any) -> str:
    return quote(str(value), safe="")


def verify_webhook(payload: bytes | str, signature: str, secret: str, *, tolerance: int = 300,
                   now: float | None = None) -> dict[str, Any]:
    """Check that a webhook came from the Hub, and read it.

    *payload* is the raw request body, before any JSON parsing. Raises :class:`HubError` when it
    is not ours.
    """
    body = payload.encode() if isinstance(payload, str) else payload
    parts = dict(p.strip().partition("=")[::2] for p in (signature or "").split(","))
    at, given = parts.get("t", ""), parts.get("v1", "")
    if not (at.isascii() and at.isdigit()) or not given.isascii() or not given:
        raise HubError("The Hub-Signature header is missing or not readable.",
                       code="bad_signature")
    want = hmac.new(secret.encode(), at.encode() + b"." + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(want, given):
        raise HubError("The signature does not match.", code="bad_signature")
    if abs((time.time() if now is None else now) - int(at)) > tolerance:
        raise HubError("The webhook is too old.", code="bad_signature")
    event: dict[str, Any] = json.loads(body)
    return event
