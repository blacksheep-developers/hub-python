import hashlib
import hmac
import json
import os
import time
import unittest

import samples
from blacksheep_hub import BlackSheepHub, HubError, verify_webhook
from every import every
from examples import examples

BASE = os.environ["HUB_TEST_URL"]


def client(key="bsk_test_full", **options):
    return BlackSheepHub(key, base_url=BASE, **options)


class HubTest(unittest.TestCase):
    def setUp(self):
        self.hub = client()

    def refused(self, call, *args, **kwargs):
        with self.assertRaises(HubError) as caught:
            call(*args, **kwargs)
        return caught.exception

    def test_every_call(self):
        every(self.hub)
        every(client("bsk_test_empty"))

    def test_the_code_we_show(self):
        samples.connect()
        examples(self.hub)
        for show in (samples.read, samples.write, samples.errors, samples.buy):
            show(self.hub)

    def test_pages(self):
        self.assertEqual([c["id"] for c in self.hub.contacts.all(limit=2)], [1, 2, 3, 4, 5])

    def test_left_out_and_emptied_are_different(self):
        made = self.hub.contacts.create(first_name="Zoë", email=None)
        self.assertEqual((made["first_name"], made["email"]), ("Zoë", None))
        self.assertIsNotNone(made["phone"])
        self.assertIsNone(self.hub.contacts.update(3, phone=None)["phone"])

    def test_refusal(self):
        error = self.refused(self.hub.contacts.get, 404)
        self.assertEqual((error.status, error.code, error.field, error.request_id),
                         (404, "not_found", "contact_id", "req_mock"))
        self.assertEqual(self.refused(client("wrong").contacts.get, 7).code, "unauthenticated")

    def test_tries_again_only_when_safe(self):
        self.assertTrue(self.hub.contacts.get(429)["id"])
        self.assertEqual(self.hub.contacts.create(first_name="Flaky")["first_name"], "Flaky")
        self.assertEqual(self.refused(self.hub.contacts.delete, 502).message, "try 1")

    def test_cannot_reach_it(self):
        away = BlackSheepHub("bsk_test_x", base_url="http://127.0.0.1:1", max_retries=0)
        error = self.refused(away.contacts.get, 7)
        self.assertEqual((error.status, error.code), (0, "connection"))

    def test_webhook(self):
        body = json.dumps({"id": "evt_1", "type": "contact.created",
                           "occurred_at": "2027-03-04T15:30:00Z", "data": {"id": 7}}).encode()

        def sign(at):
            mac = hmac.new(b"whsec", f"{at}.".encode() + body, hashlib.sha256).hexdigest()
            return f"t={at},v1={mac}"

        now = int(time.time())
        self.assertEqual(samples.webhook(body, sign(now), "whsec")["type"], "contact.created")
        self.assertEqual(verify_webhook(body, sign(now), "whsec")["data"]["id"], 7)
        for payload, signature in ((body + b" ", sign(now)), (body, sign(now - 600)), (body, "")):
            self.assertEqual(self.refused(verify_webhook, payload, signature, "whsec").code,
                             "bad_signature")


if __name__ == "__main__":
    unittest.main()
