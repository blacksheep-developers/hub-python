"""Made by sdks/generate.py from the API description. Change that, not this."""

from __future__ import annotations

from collections.abc import Iterator
from datetime import date, datetime
from typing import Literal, TypedDict, cast

from ._runtime import BASE_URL, UNSET, Http, new_key, part


class Appointment(TypedDict):
    id: int
    contact_id: int
    starts_at: str
    minutes: int
    place: str
    note: str
    status: Literal["set", "canceled"]
    booked_by: Literal["agent", "contact"]
    tell_contact: bool
    created_at: str


class AppointmentPage(TypedDict):
    data: list[Appointment]
    next_cursor: str | None


class Campaign(TypedDict):
    id: int
    name: str
    description: str | None
    #: Only an active campaign sends anything
    status: str
    active_contacts: int
    created_at: str


class CampaignContact(TypedDict):
    id: int
    campaign_id: int
    contact_id: int
    status: str
    next_step: int | None
    next_step_at: str | None
    started_at: str | None


class CampaignContactPage(TypedDict):
    data: list[CampaignContact]
    next_cursor: str | None


class CampaignList(TypedDict):
    data: list[Campaign]
    next_cursor: str | None


class CeClass(TypedDict):
    id: int
    name: str
    description: str | None
    trec_number: str | None
    ce_hours: float
    instructor: str | None
    starts_at: str | None
    ends_at: str | None
    timezone: str
    format: str | None
    #: The public price. StepStone agents attend free.
    price_cents: int
    spots_left: int | None
    place: str | None
    address: str | None
    city: str | None
    state: str | None
    zip: str | None
    url: str


class CeClassList(TypedDict):
    data: list[CeClass]
    next_cursor: str | None


class Contact(TypedDict):
    id: int
    first_name: str
    last_name: str | None
    email: str | None
    phone: str | None
    phone_secondary: str | None
    company: str | None
    job_title: str | None
    address: str | None
    city: str | None
    state: str | None
    zip: str | None
    country: str | None
    source: str | None
    marketing_channel: str | None
    marketing_campaign: str | None
    type: str
    notes: str | None
    tags: list[str]
    stage: str | None
    #: Do not call, text or email this person
    do_not_contact: bool
    #: Do not text this person
    text_opt_out: bool
    #: Send this person no marketing email
    email_opt_out: bool
    #: Fields the Hub has a value for but cannot share, such as a skip traced phone
    withheld: list[str]
    created_at: str
    updated_at: str


class ContactPage(TypedDict):
    data: list[Contact]
    #: Send as `cursor` for the next page
    next_cursor: str | None


class Deal(TypedDict):
    id: int
    title: str
    description: str | None
    deal_type: str | None
    status: str | None
    contact_id: int | None
    pipeline_id: int | None
    stage_id: int | None
    stage_name: str | None
    outcome: Literal["open", "won", "lost"]
    value_cents: int
    expected_close_date: str | None
    property_address: str | None
    property_city: str | None
    property_state_id: int | None
    property_zip: str | None
    arv_cents: int | None
    asking_price_cents: int | None
    repair_estimate_cents: int | None
    offer_cash_cents: int | None
    buy_price_cents: int | None
    resale_price_cents: int | None
    closing_costs_cents: int | None
    source: str | None
    probability: int | None
    priority: str | None
    earnest_money_due_date: str | None
    option_end_date: str | None
    inspection_date: str | None
    title_commitment_due_date: str | None
    title_objection_due_date: str | None
    financing_due_date: str | None
    assignment_due_date: str | None
    buyer_earnest_money_due_date: str | None
    a_to_b_closing_date: str | None
    b_to_c_closing_date: str | None
    dates_done: list[Literal["earnest_money_due_date", "option_end_date", "inspection_date", "title_commitment_due_date", "title_objection_due_date", "financing_due_date", "assignment_due_date", "buyer_earnest_money_due_date", "a_to_b_closing_date", "b_to_c_closing_date"]]
    archived: bool
    created_at: str
    updated_at: str


class DealAnalysis(TypedDict):
    address: str
    condition: Literal["A", "B", "C", "D", "F"]
    #: Worth fixed up
    arv: Estimate | None
    #: Worth today
    as_is: Estimate | None
    #: Rent a month
    rent: Estimate | None
    repairs: Repairs
    best_plan: Literal["wholesale", "flip", "rental", "wrap"] | None
    plans: list[PlanResult]
    #: What to send for a fuller answer
    missing: list[str]
    #: Words to show a person beside the figures
    notes: list[str]


class DealPage(TypedDict):
    data: list[Deal]
    next_cursor: str | None


class Delivery(TypedDict):
    id: int
    event_id: str
    event: str
    status: Literal["pending", "delivered", "failed"]
    attempts: int
    #: The HTTP status you answered
    last_response: int | None
    next_attempt_at: str | None
    created_at: str


class DeliveryPage(TypedDict):
    data: list[Delivery]
    next_cursor: str | None


class Estimate(TypedDict):
    cents: int
    low_cents: int | None
    high_cents: int | None
    #: sales: homes sold or leased nearby. county: the county's value. hud: HUD's fair rent. investor_rule: what a cash investor would pay. sent: your own.
    basis: Literal["sales", "county", "hud", "investor_rule", "sent"]
    #: How many sales or leases, when basis is sales
    based_on: int | None


class Event(TypedDict):
    id: int
    title: str
    kind: str | None
    description_html: str | None
    format: str
    starts_at: str | None
    ends_at: str | None
    timezone: str
    market: str | None
    place: str | None
    address: str | None
    city: str | None
    state: str | None
    zip: str | None
    price_cents: int
    has_ce_credit: bool
    url: str


class EventList(TypedDict):
    data: list[Event]
    next_cursor: str | None


class Group(TypedDict):
    id: int
    name: str
    description: str | None
    contact_count: int


class GroupList(TypedDict):
    data: list[Group]
    next_cursor: str | None


class KpiMonth(TypedDict):
    #: Closed deals the agent bought and resold
    double_closings: int
    #: Closings that paid a commission. The amounts are not in the API
    commission_closings: int
    #: Closed, and what it made is not known to this app. Never counted as 0
    closings_without_amount: int
    assignment_fees_cents: int
    #: Resale price less buy price and closing costs. Below 0 is a loss
    double_closing_profit_cents: int
    #: Assignment fees plus double-closing profit
    made_cents: int
    spent_cents: int
    qualified_leads: int
    cost_per_qualified_lead_cents: int | None
    offers: int
    contracts: int
    closed: int
    average_assignment_fee_cents: int | None
    average_double_closing_profit_cents: int | None
    #: Like 2027-03
    month: str


class KpiNumbers(TypedDict):
    #: Closed deals the agent bought and resold
    double_closings: int
    #: Closings that paid a commission. The amounts are not in the API
    commission_closings: int
    #: Closed, and what it made is not known to this app. Never counted as 0
    closings_without_amount: int
    assignment_fees_cents: int
    #: Resale price less buy price and closing costs. Below 0 is a loss
    double_closing_profit_cents: int
    #: Assignment fees plus double-closing profit
    made_cents: int
    spent_cents: int
    qualified_leads: int
    cost_per_qualified_lead_cents: int | None
    offers: int
    contracts: int
    closed: int
    average_assignment_fee_cents: int | None
    average_double_closing_profit_cents: int | None


class KpiReport(TypedDict):
    from_month: str
    to_month: str
    source: str | None
    #: Oldest first
    months: list[KpiMonth]
    total: KpiNumbers
    #: What source can be
    sources: list[str]
    #: True when some of the agent's people, deals or spending are not in these numbers: they stay inside the Hub, or the agent kept this app to some pipelines or groups. The Hub's own page can show more
    left_out: bool


class LeadList(TypedDict):
    id: int
    name: str
    kind: str
    status: str
    contact_count: int
    #: What one more lead costs, or null
    price_cents: int | None
    can_buy: bool


class LeadListPage(TypedDict):
    data: list[LeadList]
    next_cursor: str | None


class MailCampaign(TypedDict):
    first_mailed_on: str | None
    last_mailed_on: str | None
    sent: int
    #: Pieces that reached the mailbox
    delivered: int
    #: How many of delivered had no scan, so the date is worked out
    delivered_estimated: int
    #: Pieces the post office sent back
    returned: int
    #: Owners who opened the piece's link, or answered within 90 days of it
    responses: int
    appointments: int
    deals: int
    cost_cents: int
    cost_per_response_cents: int | None
    cost_per_deal_cents: int | None
    id: int
    name: str
    status: Literal["draft", "active", "paused", "done", "archived"]
    created_at: str
    started_at: str | None
    #: True when some of the agent's people, deals or spending are not in these numbers: they stay inside the Hub, or the agent kept this app to some pipelines or groups. The Hub's own page can show more
    left_out: bool


class MailCampaignDetail(TypedDict):
    first_mailed_on: str | None
    last_mailed_on: str | None
    sent: int
    #: Pieces that reached the mailbox
    delivered: int
    #: How many of delivered had no scan, so the date is worked out
    delivered_estimated: int
    #: Pieces the post office sent back
    returned: int
    #: Owners who opened the piece's link, or answered within 90 days of it
    responses: int
    appointments: int
    deals: int
    cost_cents: int
    cost_per_response_cents: int | None
    cost_per_deal_cents: int | None
    id: int
    name: str
    status: Literal["draft", "active", "paused", "done", "archived"]
    created_at: str
    started_at: str | None
    #: True when some of the agent's people, deals or spending are not in these numbers: they stay inside the Hub, or the agent kept this app to some pipelines or groups. The Hub's own page can show more
    left_out: bool
    steps: list[MailStep]


class MailCampaignPage(TypedDict):
    data: list[MailCampaign]
    next_cursor: str | None


class MailStep(TypedDict):
    first_mailed_on: str | None
    last_mailed_on: str | None
    sent: int
    #: Pieces that reached the mailbox
    delivered: int
    #: How many of delivered had no scan, so the date is worked out
    delivered_estimated: int
    #: Pieces the post office sent back
    returned: int
    #: Owners who opened the piece's link, or answered within 90 days of it
    responses: int
    appointments: int
    deals: int
    cost_cents: int
    cost_per_response_cents: int | None
    cost_per_deal_cents: int | None
    #: 1 is the first piece
    step: int
    #: Days after the piece before it
    delay_days: int | None


class MarketingNumbers(TypedDict):
    #: Closed deals the agent bought and resold
    double_closings: int
    #: Closings that paid a commission. The amounts are not in the API
    commission_closings: int
    #: Closed, and what it made is not known to this app. Never counted as 0
    closings_without_amount: int
    assignment_fees_cents: int
    #: Resale price less buy price and closing costs. Below 0 is a loss
    double_closing_profit_cents: int
    #: Assignment fees plus double-closing profit
    made_cents: int
    people: int
    leads: int
    appointments: int
    contracts: int
    closed: int
    spent_cents: int
    cost_per_lead_cents: int | None
    cost_per_closing_cents: int | None
    #: made_cents less spent_cents. Commissions are not in it
    profit_cents: int


class MarketingReport(TypedDict):
    by: Literal["source", "channel", "campaign"]
    period: Literal["30_days", "90_days", "12_months", "all_time"]
    #: Most profit first
    data: list[MarketingRow]
    total: MarketingNumbers
    #: True when some of the agent's people, deals or spending are not in these numbers: they stay inside the Hub, or the agent kept this app to some pipelines or groups. The Hub's own page can show more
    left_out: bool
    next_cursor: str | None


class MarketingRow(TypedDict):
    #: Closed deals the agent bought and resold
    double_closings: int
    #: Closings that paid a commission. The amounts are not in the API
    commission_closings: int
    #: Closed, and what it made is not known to this app. Never counted as 0
    closings_without_amount: int
    assignment_fees_cents: int
    #: Resale price less buy price and closing costs. Below 0 is a loss
    double_closing_profit_cents: int
    #: Assignment fees plus double-closing profit
    made_cents: int
    people: int
    leads: int
    appointments: int
    contracts: int
    closed: int
    spent_cents: int
    cost_per_lead_cents: int | None
    cost_per_closing_cents: int | None
    #: made_cents less spent_cents. Commissions are not in it
    profit_cents: int
    #: The source, channel or campaign, or "Not recorded"
    name: str


class Me(TypedDict):
    app: str
    mode: Literal["live", "test"]
    #: null for a test key
    agent_id: int | None
    permissions: list[str]
    monthly_cap_cents: int
    spent_this_month_cents: int


class Message(TypedDict):
    id: int
    contact_id: int
    channel: Literal["text", "email"]
    direction: Literal["sent", "received"]
    subject: str | None
    text: str
    #: Who sent it, when it was sent
    sent_by: Literal["agent", "app", "automatic"] | None
    created_at: str


class MessagePage(TypedDict):
    data: list[Message]
    next_cursor: str | None


class NewWebhook(TypedDict):
    id: int
    url: str
    events: list[str]
    status: Literal["active", "disabled"]
    failing_since: str | None
    created_at: str
    #: Signs every notice. Shown this once.
    secret: str


class Note(TypedDict):
    id: int
    contact_id: int
    text: str
    pinned: bool
    author: str
    created_at: str


class NoteList(TypedDict):
    data: list[Note]
    next_cursor: str | None


class Ping(TypedDict):
    event_id: str


class Pipeline(TypedDict):
    id: int
    name: str
    is_default: bool
    is_shared: bool
    #: True for the agent's own deals, such as wholesale, not a client's
    is_own_deals: bool
    stages: list[Stage]


class PipelineList(TypedDict):
    data: list[Pipeline]
    next_cursor: str | None


class PlanResult(TypedDict):
    plan: Literal["wholesale", "flip", "rental", "wrap"]
    #: Against the agent's own targets
    grade: Literal["A", "B", "C", "D", "F"] | None
    #: After every cost, over the whole plan: for a rental, the years it is kept
    profit_cents: int | None
    #: Cash each month, for a rental or a wrap
    monthly_cents: int | None
    cash_needed_cents: int | None
    #: A year's cash on the cash left in
    cash_on_cash_pct: float | None
    #: How long the plan runs
    months: int | None
    #: The most to pay and still meet the agent's targets
    max_price_cents: int | None
    #: What is missing, when there is no result
    why_not: str | None


class Profile(TypedDict):
    id: int
    first_name: str
    last_name: str
    name: str
    title: str
    email: str
    phone: str
    license_number: str
    bio: str
    photo_url: str | None


class PropertyRecord(TypedDict):
    county: str
    address: str
    city: str | None
    zip: str | None
    owner_name: str | None
    #: The county hides this owner
    confidential: bool
    mailing_address: str | None
    mailing_city: str | None
    mailing_state: str | None
    mailing_zip: str | None
    year_built: int | None
    living_sqft: int | None
    land_acres: float | None
    #: The county's value
    market_value_cents: int | None
    tax_year: int | None
    #: When the county's file is from
    as_of: str | None


class Purchase(TypedDict):
    list_id: int
    requested: int
    bought: int
    #: Found, but already in the agent's contacts: free
    already_yours: int
    price_cents: int
    cost_cents: int
    contact_ids: list[int]
    stopped_because: Literal["no_more_leads", "wallet_empty"] | None


class Reminder(TypedDict):
    id: int
    title: str
    description: str | None
    remind_at: str
    repeats: Literal["one_time", "daily", "weekly", "monthly", "yearly"]
    completed: bool
    contact_id: int | None
    created_at: str


class ReminderPage(TypedDict):
    data: list[Reminder]
    next_cursor: str | None


class Repairs(TypedDict):
    #: To make it like new
    full_cents: int | None
    #: To make it ready to rent
    rent_ready_cents: int | None
    basis: Literal["estimate", "sent"]


class Stage(TypedDict):
    id: int
    name: str
    is_won: bool
    is_lost: bool


class Task(TypedDict):
    id: int
    title: str
    description: str | None
    status: Literal["pending", "in_progress", "completed"]
    priority: Literal["low", "medium", "high", "urgent"]
    due_date: str | None
    due_time: str | None
    contact_id: int | None
    #: Who it is for
    assigned_to: int | None
    completed_at: str | None
    created_at: str
    updated_at: str


class TaskPage(TypedDict):
    data: list[Task]
    next_cursor: str | None


class TaskPeople(TypedDict):
    data: list[TaskPerson]
    next_cursor: str | None


class TaskPerson(TypedDict):
    id: int
    name: str
    #: The agent this app works for
    is_agent: bool


class Transaction(TypedDict):
    id: int
    address: str | None
    kind: Literal["sale", "lease", "referral", "retainer", "other"]
    status: Literal["open", "closed"]
    closed_on: str | None
    #: Another agent's file that this agent is also on
    shared: bool


class TransactionPage(TypedDict):
    data: list[Transaction]
    next_cursor: str | None


class Webhook(TypedDict):
    id: int
    url: str
    events: list[str]
    status: Literal["active", "disabled"]
    failing_since: str | None
    created_at: str


class WebhookList(TypedDict):
    data: list[Webhook]
    next_cursor: str | None


class Account:
    def __init__(self, http: Http) -> None:
        self._http = http

    def me(
            self) -> Me:
        """Check a key: its app, its permissions and its spending."""
        return cast(Me, self._http.send("GET", "/me"))

    def profile(
            self) -> Profile:
        """Get the agent's profile. Needs `profile:read`."""
        return cast(Profile, self._http.send("GET", "/profile"))


class Contacts:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            first_name: str,
            last_name: str | None = UNSET,
            email: str | None = UNSET,
            phone: str | None = UNSET,
            phone_secondary: str | None = UNSET,
            company: str | None = UNSET,
            job_title: str | None = UNSET,
            address: str | None = UNSET,
            city: str | None = UNSET,
            state: str | None = UNSET,
            zip: str | None = UNSET,
            country: str | None = UNSET,
            source: str | None = UNSET,
            marketing_channel: str | None = UNSET,
            marketing_campaign: str | None = UNSET,
            notes: str | None = UNSET,
            type: str | None = UNSET,
            stage: Literal["prospect", "new", "contacted", "appointment", "agreement", "closed", "nurture", "dead"] | None = UNSET,
            tags: list[str] | None = UNSET,
            do_not_contact: bool | None = UNSET,
            text_opt_out: bool | None = UNSET,
            email_opt_out: bool | None = UNSET,
            idempotency_key: str | None = None) -> Contact:
        """Add a contact. Needs `contacts:write`.

        source: Where this person came from
        marketing_channel: How your marketing reached them, like Direct mail
        marketing_campaign: Which campaign, like October postcards
        type: Buyer, Seller, Lead and so on
        stage: Where they are with the agent
        tags: Replaces every tag
        do_not_contact: true: nobody calls, texts or emails them. Only the agent can undo it.
        text_opt_out: true: no more texts. Only the agent or the person can undo it.
        email_opt_out: true: no more marketing email. Only the agent or the person can undo it.
        """
        return cast(Contact, self._http.send("POST", "/contacts", body={"last_name": last_name, "email": email, "phone": phone, "phone_secondary": phone_secondary, "company": company, "job_title": job_title, "address": address, "city": city, "state": state, "zip": zip, "country": country, "source": source, "marketing_channel": marketing_channel, "marketing_campaign": marketing_campaign, "notes": notes, "type": type, "stage": stage, "tags": tags, "do_not_contact": do_not_contact, "text_opt_out": text_opt_out, "email_opt_out": email_opt_out, "first_name": first_name}, key=idempotency_key or new_key()))

    def get(
            self,
            contact_id: int) -> Contact:
        """Get a contact. Needs `contacts:read`."""
        return cast(Contact, self._http.send("GET", f"/contacts/{part(contact_id)}"))

    def update(
            self,
            contact_id: int,
            *,
            last_name: str | None = UNSET,
            email: str | None = UNSET,
            phone: str | None = UNSET,
            phone_secondary: str | None = UNSET,
            company: str | None = UNSET,
            job_title: str | None = UNSET,
            address: str | None = UNSET,
            city: str | None = UNSET,
            state: str | None = UNSET,
            zip: str | None = UNSET,
            country: str | None = UNSET,
            source: str | None = UNSET,
            marketing_channel: str | None = UNSET,
            marketing_campaign: str | None = UNSET,
            notes: str | None = UNSET,
            type: str | None = UNSET,
            stage: Literal["prospect", "new", "contacted", "appointment", "agreement", "closed", "nurture", "dead"] | None = UNSET,
            tags: list[str] | None = UNSET,
            do_not_contact: bool | None = UNSET,
            text_opt_out: bool | None = UNSET,
            email_opt_out: bool | None = UNSET,
            first_name: str | None = UNSET,
            add_tags: list[str] | None = UNSET,
            remove_tags: list[str] | None = UNSET) -> Contact:
        """Change a contact. Needs `contacts:write`.

        source: Where this person came from
        marketing_channel: How your marketing reached them, like Direct mail
        marketing_campaign: Which campaign, like October postcards
        type: Buyer, Seller, Lead and so on
        stage: Where they are with the agent
        tags: Replaces every tag
        do_not_contact: true: nobody calls, texts or emails them. Only the agent can undo it.
        text_opt_out: true: no more texts. Only the agent or the person can undo it.
        email_opt_out: true: no more marketing email. Only the agent or the person can undo it.
        add_tags: Adds to their tags
        remove_tags: Takes tags off
        """
        return cast(Contact, self._http.send("PATCH", f"/contacts/{part(contact_id)}", body={"last_name": last_name, "email": email, "phone": phone, "phone_secondary": phone_secondary, "company": company, "job_title": job_title, "address": address, "city": city, "state": state, "zip": zip, "country": country, "source": source, "marketing_channel": marketing_channel, "marketing_campaign": marketing_campaign, "notes": notes, "type": type, "stage": stage, "tags": tags, "do_not_contact": do_not_contact, "text_opt_out": text_opt_out, "email_opt_out": email_opt_out, "first_name": first_name, "add_tags": add_tags, "remove_tags": remove_tags}))

    def delete(
            self,
            contact_id: int) -> None:
        """Remove a contact. Needs `contacts:write`."""
        self._http.send("DELETE", f"/contacts/{part(contact_id)}")

    def merge(
            self,
            contact_id: int,
            *,
            duplicate_id: int) -> Contact:
        """Merge a duplicate into a contact. Needs `contacts:write`.

        duplicate_id: The contact that goes away. Everything on it moves.
        """
        return cast(Contact, self._http.send("POST", f"/contacts/{part(contact_id)}/merge", body={"duplicate_id": duplicate_id}))

    def all(
            self,
            *,
            limit: int | None = None,
            email: str | None = None,
            phone: str | None = None,
            q: str | None = None,
            updated_since: str | datetime | None = None,
            group_id: int | None = None) -> Iterator[Contact]:
        """List contacts, page after page. Needs `contacts:read`.

        q: Name, company or address
        """
        return self._http.pages("/contacts", {"limit": limit, "email": email, "phone": phone, "q": q, "updated_since": updated_since, "group_id": group_id})

    def list(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            email: str | None = None,
            phone: str | None = None,
            q: str | None = None,
            updated_since: str | datetime | None = None,
            group_id: int | None = None) -> ContactPage:
        """List contacts. Needs `contacts:read`.

        q: Name, company or address
        """
        return cast(ContactPage, self._http.send("GET", "/contacts", query={"limit": limit, "cursor": cursor, "email": email, "phone": phone, "q": q, "updated_since": updated_since, "group_id": group_id}))


class Groups:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            name: str,
            description: str | None = UNSET,
            idempotency_key: str | None = None) -> Group:
        """Add a group. Needs `contacts:write`."""
        return cast(Group, self._http.send("POST", "/groups", body={"name": name, "description": description}, key=idempotency_key or new_key()))

    def get(
            self,
            group_id: int) -> Group:
        """Get a group. Needs `contacts:read`."""
        return cast(Group, self._http.send("GET", f"/groups/{part(group_id)}"))

    def delete(
            self,
            group_id: int) -> None:
        """Remove a group. Its contacts stay. Needs `contacts:write`."""
        self._http.send("DELETE", f"/groups/{part(group_id)}")

    def add_contacts(
            self,
            group_id: int,
            *,
            contact_ids: list[int],
            idempotency_key: str | None = None) -> Group:
        """Put contacts in a group. Needs `contacts:write`."""
        return cast(Group, self._http.send("POST", f"/groups/{part(group_id)}/contacts", body={"contact_ids": contact_ids}, key=idempotency_key or new_key()))

    def remove_contact(
            self,
            group_id: int,
            contact_id: int) -> None:
        """Take a contact out of a group. Needs `contacts:write`."""
        self._http.send("DELETE", f"/groups/{part(group_id)}/contacts/{part(contact_id)}")

    def list(
            self) -> GroupList:
        """List groups. Needs `contacts:read`."""
        return cast(GroupList, self._http.send("GET", "/groups"))


class Messages:
    def __init__(self, http: Http) -> None:
        self._http = http

    def send(
            self,
            contact_id: int,
            *,
            channel: Literal["text", "email"],
            text: str,
            subject: str | None = UNSET,
            idempotency_key: str | None = None) -> Message:
        """Send one text or email. Needs `messages:send`.

        text: What to say. A text can be 1,200 characters at most.
        subject: For an email
        """
        return cast(Message, self._http.send("POST", f"/contacts/{part(contact_id)}/messages", body={"channel": channel, "text": text, "subject": subject}, key=idempotency_key or new_key()))

    def all(
            self,
            contact_id: int,
            *,
            limit: int | None = None) -> Iterator[Message]:
        """List texts and emails with a contact, page after page. Needs `messages:read`."""
        return self._http.pages(f"/contacts/{part(contact_id)}/messages", {"limit": limit})

    def list(
            self,
            contact_id: int,
            *,
            limit: int | None = None,
            cursor: str | None = None) -> MessagePage:
        """List texts and emails with a contact. Needs `messages:read`."""
        return cast(MessagePage, self._http.send("GET", f"/contacts/{part(contact_id)}/messages", query={"limit": limit, "cursor": cursor}))


class Notes:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            contact_id: int,
            *,
            text: str,
            pinned: bool = UNSET,
            idempotency_key: str | None = None) -> Note:
        """Add a note to a contact. Needs `notes:write`.

        pinned: Keep it above the other notes
        """
        return cast(Note, self._http.send("POST", f"/contacts/{part(contact_id)}/notes", body={"text": text, "pinned": pinned}, key=idempotency_key or new_key()))

    def list(
            self,
            contact_id: int) -> NoteList:
        """List a contact's notes. Needs `notes:read`."""
        return cast(NoteList, self._http.send("GET", f"/contacts/{part(contact_id)}/notes"))


class Tasks:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            title: str,
            description: str | None = UNSET,
            due_date: str | date | None = UNSET,
            due_time: str | None = UNSET,
            priority: Literal["low", "medium", "high", "urgent"] | None = UNSET,
            assigned_to: int | None = UNSET,
            contact_id: int | None = UNSET,
            idempotency_key: str | None = None) -> Task:
        """Add a task. Needs `tasks:write`.

        due_time: 24 hour, Central: 14:30
        assigned_to: Someone on the agent's team, from `listTaskPeople`
        """
        return cast(Task, self._http.send("POST", "/tasks", body={"description": description, "due_date": due_date, "due_time": due_time, "priority": priority, "assigned_to": assigned_to, "title": title, "contact_id": contact_id}, key=idempotency_key or new_key()))

    def people(
            self) -> TaskPeople:
        """List who a task can be given to. Needs `tasks:read`."""
        return cast(TaskPeople, self._http.send("GET", "/tasks/people"))

    def get(
            self,
            task_id: int) -> Task:
        """Get a task. Needs `tasks:read`."""
        return cast(Task, self._http.send("GET", f"/tasks/{part(task_id)}"))

    def update(
            self,
            task_id: int,
            *,
            description: str | None = UNSET,
            due_date: str | date | None = UNSET,
            due_time: str | None = UNSET,
            priority: Literal["low", "medium", "high", "urgent"] | None = UNSET,
            assigned_to: int | None = UNSET,
            title: str | None = UNSET,
            completed: bool | None = UNSET) -> Task:
        """Change, finish or reopen a task. Needs `tasks:write`.

        due_time: 24 hour, Central: 14:30
        assigned_to: Someone on the agent's team, from `listTaskPeople`
        completed: true finishes it, false reopens it
        """
        return cast(Task, self._http.send("PATCH", f"/tasks/{part(task_id)}", body={"description": description, "due_date": due_date, "due_time": due_time, "priority": priority, "assigned_to": assigned_to, "title": title, "completed": completed}))

    def delete(
            self,
            task_id: int) -> None:
        """Remove a task. Needs `tasks:write`."""
        self._http.send("DELETE", f"/tasks/{part(task_id)}")

    def all(
            self,
            *,
            limit: int | None = None,
            status: Literal["pending", "in_progress", "completed"] | None = None,
            contact_id: int | None = None,
            due_before: str | date | None = None) -> Iterator[Task]:
        """List tasks, page after page. Needs `tasks:read`."""
        return self._http.pages("/tasks", {"limit": limit, "status": status, "contact_id": contact_id, "due_before": due_before})

    def list(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            status: Literal["pending", "in_progress", "completed"] | None = None,
            contact_id: int | None = None,
            due_before: str | date | None = None) -> TaskPage:
        """List tasks. Needs `tasks:read`."""
        return cast(TaskPage, self._http.send("GET", "/tasks", query={"limit": limit, "cursor": cursor, "status": status, "contact_id": contact_id, "due_before": due_before}))


class Reminders:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            title: str,
            remind_at: str | datetime,
            description: str | None = UNSET,
            contact_id: int | None = UNSET,
            repeats: Literal["one_time", "daily", "weekly", "monthly", "yearly"] = UNSET,
            email: bool = UNSET,
            idempotency_key: str | None = None) -> Reminder:
        """Add a reminder. Needs `reminders:write`.

        remind_at: With an offset: 2027-02-03T09:00:00-06:00
        email: Email the agent too, not only the Hub's bell
        """
        return cast(Reminder, self._http.send("POST", "/reminders", body={"title": title, "remind_at": remind_at, "description": description, "contact_id": contact_id, "repeats": repeats, "email": email}, key=idempotency_key or new_key()))

    def get(
            self,
            reminder_id: int) -> Reminder:
        """Get a reminder. Needs `reminders:read`."""
        return cast(Reminder, self._http.send("GET", f"/reminders/{part(reminder_id)}"))

    def update(
            self,
            reminder_id: int,
            *,
            title: str | None = UNSET,
            remind_at: str | datetime | None = UNSET,
            description: str | None = UNSET,
            completed: bool | None = UNSET) -> Reminder:
        """Change, finish or reopen a reminder. Needs `reminders:write`."""
        return cast(Reminder, self._http.send("PATCH", f"/reminders/{part(reminder_id)}", body={"title": title, "remind_at": remind_at, "description": description, "completed": completed}))

    def delete(
            self,
            reminder_id: int) -> None:
        """Remove a reminder. Needs `reminders:write`."""
        self._http.send("DELETE", f"/reminders/{part(reminder_id)}")

    def all(
            self,
            *,
            limit: int | None = None,
            completed: bool | None = None) -> Iterator[Reminder]:
        """List reminders, page after page. Needs `reminders:read`."""
        return self._http.pages("/reminders", {"limit": limit, "completed": completed})

    def list(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            completed: bool | None = None) -> ReminderPage:
        """List reminders. Needs `reminders:read`."""
        return cast(ReminderPage, self._http.send("GET", "/reminders", query={"limit": limit, "cursor": cursor, "completed": completed}))


class Pipelines:
    def __init__(self, http: Http) -> None:
        self._http = http

    def list(
            self) -> PipelineList:
        """List pipelines and their stages. Needs `deals:read`."""
        return cast(PipelineList, self._http.send("GET", "/pipelines"))


class Deals:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            title: str,
            description: str | None = UNSET,
            deal_type: str | None = UNSET,
            contact_id: int | None = UNSET,
            pipeline_id: int | None = UNSET,
            stage_id: int | None = UNSET,
            expected_close_date: str | date | None = UNSET,
            property_address: str | None = UNSET,
            property_city: str | None = UNSET,
            property_state_id: int | None = UNSET,
            property_zip: str | None = UNSET,
            arv_cents: int | None = UNSET,
            asking_price_cents: int | None = UNSET,
            repair_estimate_cents: int | None = UNSET,
            offer_cash_cents: int | None = UNSET,
            buy_price_cents: int | None = UNSET,
            resale_price_cents: int | None = UNSET,
            closing_costs_cents: int | None = UNSET,
            source: str | None = UNSET,
            probability: int | None = UNSET,
            priority: Literal["low", "medium", "high", "urgent"] | None = UNSET,
            earnest_money_due_date: str | date | None = UNSET,
            option_end_date: str | date | None = UNSET,
            inspection_date: str | date | None = UNSET,
            title_commitment_due_date: str | date | None = UNSET,
            title_objection_due_date: str | date | None = UNSET,
            financing_due_date: str | date | None = UNSET,
            assignment_due_date: str | date | None = UNSET,
            buyer_earnest_money_due_date: str | date | None = UNSET,
            a_to_b_closing_date: str | date | None = UNSET,
            b_to_c_closing_date: str | date | None = UNSET,
            dates_done: list[Literal["earnest_money_due_date", "option_end_date", "inspection_date", "title_commitment_due_date", "title_objection_due_date", "financing_due_date", "assignment_due_date", "buyer_earnest_money_due_date", "a_to_b_closing_date", "b_to_c_closing_date"]] | None = UNSET,
            value_cents: int = UNSET,
            idempotency_key: str | None = None) -> Deal:
        """Add a deal. Needs `deals:write`.

        pipeline_id: Leave out for the agent's default
        stage_id: Leave out for the first stage
        property_state_id: Texas is 51
        buy_price_cents: Double closing: what the agent pays the seller
        resale_price_cents: Double closing: what the end buyer pays the agent
        closing_costs_cents: Double closing: what both closings cost the agent
        earnest_money_due_date: Earnest money and option fee
        option_end_date: End of the option period
        inspection_date: Inspection or walkthrough
        title_commitment_due_date: Title commitment
        title_objection_due_date: Title objections
        financing_due_date: Financing approval
        assignment_due_date: Assignment signed by
        buyer_earnest_money_due_date: Your buyer's earnest money
        a_to_b_closing_date: Double closing: the agent buys from the seller
        b_to_c_closing_date: Double closing: the agent resells to the end buyer
        dates_done: The dates already met. Replaces the list
        """
        return cast(Deal, self._http.send("POST", "/deals", body={"description": description, "deal_type": deal_type, "contact_id": contact_id, "pipeline_id": pipeline_id, "stage_id": stage_id, "expected_close_date": expected_close_date, "property_address": property_address, "property_city": property_city, "property_state_id": property_state_id, "property_zip": property_zip, "arv_cents": arv_cents, "asking_price_cents": asking_price_cents, "repair_estimate_cents": repair_estimate_cents, "offer_cash_cents": offer_cash_cents, "buy_price_cents": buy_price_cents, "resale_price_cents": resale_price_cents, "closing_costs_cents": closing_costs_cents, "source": source, "probability": probability, "priority": priority, "earnest_money_due_date": earnest_money_due_date, "option_end_date": option_end_date, "inspection_date": inspection_date, "title_commitment_due_date": title_commitment_due_date, "title_objection_due_date": title_objection_due_date, "financing_due_date": financing_due_date, "assignment_due_date": assignment_due_date, "buyer_earnest_money_due_date": buyer_earnest_money_due_date, "a_to_b_closing_date": a_to_b_closing_date, "b_to_c_closing_date": b_to_c_closing_date, "dates_done": dates_done, "title": title, "value_cents": value_cents}, key=idempotency_key or new_key()))

    def get(
            self,
            deal_id: int) -> Deal:
        """Get a deal. Needs `deals:read`."""
        return cast(Deal, self._http.send("GET", f"/deals/{part(deal_id)}"))

    def update(
            self,
            deal_id: int,
            *,
            description: str | None = UNSET,
            deal_type: str | None = UNSET,
            contact_id: int | None = UNSET,
            pipeline_id: int | None = UNSET,
            stage_id: int | None = UNSET,
            expected_close_date: str | date | None = UNSET,
            property_address: str | None = UNSET,
            property_city: str | None = UNSET,
            property_state_id: int | None = UNSET,
            property_zip: str | None = UNSET,
            arv_cents: int | None = UNSET,
            asking_price_cents: int | None = UNSET,
            repair_estimate_cents: int | None = UNSET,
            offer_cash_cents: int | None = UNSET,
            buy_price_cents: int | None = UNSET,
            resale_price_cents: int | None = UNSET,
            closing_costs_cents: int | None = UNSET,
            source: str | None = UNSET,
            probability: int | None = UNSET,
            priority: Literal["low", "medium", "high", "urgent"] | None = UNSET,
            earnest_money_due_date: str | date | None = UNSET,
            option_end_date: str | date | None = UNSET,
            inspection_date: str | date | None = UNSET,
            title_commitment_due_date: str | date | None = UNSET,
            title_objection_due_date: str | date | None = UNSET,
            financing_due_date: str | date | None = UNSET,
            assignment_due_date: str | date | None = UNSET,
            buyer_earnest_money_due_date: str | date | None = UNSET,
            a_to_b_closing_date: str | date | None = UNSET,
            b_to_c_closing_date: str | date | None = UNSET,
            dates_done: list[Literal["earnest_money_due_date", "option_end_date", "inspection_date", "title_commitment_due_date", "title_objection_due_date", "financing_due_date", "assignment_due_date", "buyer_earnest_money_due_date", "a_to_b_closing_date", "b_to_c_closing_date"]] | None = UNSET,
            title: str | None = UNSET,
            value_cents: int | None = UNSET) -> Deal:
        """Change or move a deal. Needs `deals:write`.

        pipeline_id: Leave out for the agent's default
        stage_id: Leave out for the first stage
        property_state_id: Texas is 51
        buy_price_cents: Double closing: what the agent pays the seller
        resale_price_cents: Double closing: what the end buyer pays the agent
        closing_costs_cents: Double closing: what both closings cost the agent
        earnest_money_due_date: Earnest money and option fee
        option_end_date: End of the option period
        inspection_date: Inspection or walkthrough
        title_commitment_due_date: Title commitment
        title_objection_due_date: Title objections
        financing_due_date: Financing approval
        assignment_due_date: Assignment signed by
        buyer_earnest_money_due_date: Your buyer's earnest money
        a_to_b_closing_date: Double closing: the agent buys from the seller
        b_to_c_closing_date: Double closing: the agent resells to the end buyer
        dates_done: The dates already met. Replaces the list
        """
        return cast(Deal, self._http.send("PATCH", f"/deals/{part(deal_id)}", body={"description": description, "deal_type": deal_type, "contact_id": contact_id, "pipeline_id": pipeline_id, "stage_id": stage_id, "expected_close_date": expected_close_date, "property_address": property_address, "property_city": property_city, "property_state_id": property_state_id, "property_zip": property_zip, "arv_cents": arv_cents, "asking_price_cents": asking_price_cents, "repair_estimate_cents": repair_estimate_cents, "offer_cash_cents": offer_cash_cents, "buy_price_cents": buy_price_cents, "resale_price_cents": resale_price_cents, "closing_costs_cents": closing_costs_cents, "source": source, "probability": probability, "priority": priority, "earnest_money_due_date": earnest_money_due_date, "option_end_date": option_end_date, "inspection_date": inspection_date, "title_commitment_due_date": title_commitment_due_date, "title_objection_due_date": title_objection_due_date, "financing_due_date": financing_due_date, "assignment_due_date": assignment_due_date, "buyer_earnest_money_due_date": buyer_earnest_money_due_date, "a_to_b_closing_date": a_to_b_closing_date, "b_to_c_closing_date": b_to_c_closing_date, "dates_done": dates_done, "title": title, "value_cents": value_cents}))

    def delete(
            self,
            deal_id: int) -> None:
        """Remove a deal. Needs `deals:write`."""
        self._http.send("DELETE", f"/deals/{part(deal_id)}")

    def all(
            self,
            *,
            limit: int | None = None,
            pipeline_id: int | None = None,
            contact_id: int | None = None,
            archived: bool | None = None) -> Iterator[Deal]:
        """List deals, page after page. Needs `deals:read`."""
        return self._http.pages("/deals", {"limit": limit, "pipeline_id": pipeline_id, "contact_id": contact_id, "archived": archived})

    def list(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            pipeline_id: int | None = None,
            contact_id: int | None = None,
            archived: bool | None = None) -> DealPage:
        """List deals. Needs `deals:read`."""
        return cast(DealPage, self._http.send("GET", "/deals", query={"limit": limit, "cursor": cursor, "pipeline_id": pipeline_id, "contact_id": contact_id, "archived": archived}))


class Appointments:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            contact_id: int,
            starts_at: str | datetime,
            place: str = UNSET,
            note: str = UNSET,
            tell_contact: bool = UNSET,
            idempotency_key: str | None = None) -> Appointment:
        """Book an appointment. Needs `appointments:write`.

        starts_at: With an offset: 2027-02-03T09:00:00-06:00
        note: For the agent. The contact never sees it.
        tell_contact: Text or email the contact as the agent, now and before the visit
        """
        return cast(Appointment, self._http.send("POST", "/appointments", body={"contact_id": contact_id, "starts_at": starts_at, "place": place, "note": note, "tell_contact": tell_contact}, key=idempotency_key or new_key()))

    def get(
            self,
            appointment_id: int) -> Appointment:
        """Get an appointment. Needs `appointments:read`."""
        return cast(Appointment, self._http.send("GET", f"/appointments/{part(appointment_id)}"))

    def move(
            self,
            appointment_id: int,
            *,
            starts_at: str | datetime) -> Appointment:
        """Move an appointment to another time. Needs `appointments:write`."""
        return cast(Appointment, self._http.send("PATCH", f"/appointments/{part(appointment_id)}", body={"starts_at": starts_at}))

    def cancel(
            self,
            appointment_id: int,
            *,
            idempotency_key: str | None = None) -> Appointment:
        """Cancel an appointment. Needs `appointments:write`."""
        return cast(Appointment, self._http.send("POST", f"/appointments/{part(appointment_id)}/cancel", key=idempotency_key or new_key()))

    def all(
            self,
            *,
            limit: int | None = None,
            contact_id: int | None = None,
            status: Literal["set", "canceled"] | None = None,
            starts_after: str | datetime | None = None) -> Iterator[Appointment]:
        """List appointments, page after page. Needs `appointments:read`."""
        return self._http.pages("/appointments", {"limit": limit, "contact_id": contact_id, "status": status, "starts_after": starts_after})

    def list(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            contact_id: int | None = None,
            status: Literal["set", "canceled"] | None = None,
            starts_after: str | datetime | None = None) -> AppointmentPage:
        """List appointments. Needs `appointments:read`."""
        return cast(AppointmentPage, self._http.send("GET", "/appointments", query={"limit": limit, "cursor": cursor, "contact_id": contact_id, "status": status, "starts_after": starts_after}))


class Campaigns:
    def __init__(self, http: Http) -> None:
        self._http = http

    def list_contacts_all(
            self,
            campaign_id: int,
            *,
            limit: int | None = None) -> Iterator[CampaignContact]:
        """List who is in a campaign, page after page. Needs `campaigns:read`."""
        return self._http.pages(f"/campaigns/{part(campaign_id)}/contacts", {"limit": limit})

    def list_contacts(
            self,
            campaign_id: int,
            *,
            limit: int | None = None,
            cursor: str | None = None) -> CampaignContactPage:
        """List who is in a campaign. Needs `campaigns:read`."""
        return cast(CampaignContactPage, self._http.send("GET", f"/campaigns/{part(campaign_id)}/contacts", query={"limit": limit, "cursor": cursor}))

    def add_contact(
            self,
            campaign_id: int,
            *,
            contact_id: int,
            idempotency_key: str | None = None) -> CampaignContact:
        """Put a contact in a campaign. Needs `campaigns:write`."""
        return cast(CampaignContact, self._http.send("POST", f"/campaigns/{part(campaign_id)}/contacts", body={"contact_id": contact_id}, key=idempotency_key or new_key()))

    def stop_contact(
            self,
            campaign_id: int,
            contact_id: int) -> None:
        """Stop a campaign for a contact. Needs `campaigns:write`."""
        self._http.send("DELETE", f"/campaigns/{part(campaign_id)}/contacts/{part(contact_id)}")

    def list(
            self) -> CampaignList:
        """List campaigns. Needs `campaigns:read`."""
        return cast(CampaignList, self._http.send("GET", "/campaigns"))


class Lists:
    def __init__(self, http: Http) -> None:
        self._http = http

    def list_contacts_all(
            self,
            list_id: int,
            *,
            limit: int | None = None) -> Iterator[Contact]:
        """List who is on a lead list, page after page. Needs `lists:read`."""
        return self._http.pages(f"/lists/{part(list_id)}/contacts", {"limit": limit})

    def list_contacts(
            self,
            list_id: int,
            *,
            limit: int | None = None,
            cursor: str | None = None) -> ContactPage:
        """List who is on a lead list. Needs `lists:read`."""
        return cast(ContactPage, self._http.send("GET", f"/lists/{part(list_id)}/contacts", query={"limit": limit, "cursor": cursor}))

    def buy(
            self,
            list_id: int,
            *,
            max_leads: int,
            idempotency_key: str | None = None) -> Purchase:
        """Buy more leads for a list, from the agent's wallet. Needs `leads:buy`.

        max_leads: The most to buy now
        """
        return cast(Purchase, self._http.send("POST", f"/lists/{part(list_id)}/buy", body={"max_leads": max_leads}, key=idempotency_key or new_key()))

    def list(
            self) -> LeadListPage:
        """List lead lists. Needs `lists:read`."""
        return cast(LeadListPage, self._http.send("GET", "/lists"))


class Homes:
    def __init__(self, http: Http) -> None:
        self._http = http

    def analyze_deal(
            self,
            *,
            address: str,
            price_cents: int | None = UNSET,
            repairs_cents: int | None = UNSET,
            arv_cents: int | None = UNSET,
            as_is_cents: int | None = UNSET,
            rent_cents: int | None = UNSET,
            condition: Literal["A", "B", "C", "D", "F"] | None = UNSET,
            beds: int | None = UNSET,
            baths: float | None = UNSET,
            sqft: int | None = UNSET,
            year_built: int | None = UNSET) -> DealAnalysis:
        """Analyze a deal. Needs `analysis:read`.

        address: Street, city and ZIP code: 100 Sample St, Austin, TX 78701
        price_cents: What you would pay for it
        repairs_cents: Repairs to make it like new, before any cushion. The agent's cushion, 10% unless they changed it, is added.
        arv_cents: Worth fixed up
        as_is_cents: Worth today
        rent_cents: Rent a month
        condition: A is like new, C needs cosmetic work, F is a gut job
        """
        return cast(DealAnalysis, self._http.send("POST", "/deal-analysis", body={"address": address, "price_cents": price_cents, "repairs_cents": repairs_cents, "arv_cents": arv_cents, "as_is_cents": as_is_cents, "rent_cents": rent_cents, "condition": condition, "beds": beds, "baths": baths, "sqft": sqft, "year_built": year_built}))

    def get_property_record(
            self,
            *,
            address: str,
            zip: str) -> PropertyRecord:
        """Look up a county property record. Needs `property:read`.

        address: The street address, with any unit: 100 Sample St
        zip: Its five digit ZIP code
        """
        return cast(PropertyRecord, self._http.send("POST", "/property-record", body={"address": address, "zip": zip}))


class Reports:
    def __init__(self, http: Http) -> None:
        self._http = http

    def kpis(
            self,
            *,
            from_month: str | None = None,
            to_month: str | None = None,
            source: str | None = None) -> KpiReport:
        """Read the KPI dashboard, month by month. Needs `reports:read`.

        from_month: A month, like 2027-03
        to_month: A month, like 2027-03
        """
        return cast(KpiReport, self._http.send("GET", "/reports/kpis", query={"from_month": from_month, "to_month": to_month, "source": source}))

    def marketing(
            self,
            *,
            by: Literal["source", "channel", "campaign"] | None = None,
            period: Literal["30_days", "90_days", "12_months", "all_time"] | None = None) -> MarketingReport:
        """Read cost, leads, deals and profit by source, channel or campaign. Needs `reports:read`.

        period: When the people were added
        """
        return cast(MarketingReport, self._http.send("GET", "/reports/marketing", query={"by": by, "period": period}))

    def mail_campaigns_all(
            self,
            *,
            limit: int | None = None,
            status: Literal["draft", "active", "paused", "done", "archived"] | None = None) -> Iterator[MailCampaign]:
        """List mail campaigns and their results, page after page. Needs `reports:read`."""
        return self._http.pages("/mail-campaigns", {"limit": limit, "status": status})

    def mail_campaigns(
            self,
            *,
            limit: int | None = None,
            cursor: str | None = None,
            status: Literal["draft", "active", "paused", "done", "archived"] | None = None) -> MailCampaignPage:
        """List mail campaigns and their results. Needs `reports:read`."""
        return cast(MailCampaignPage, self._http.send("GET", "/mail-campaigns", query={"limit": limit, "cursor": cursor, "status": status}))

    def mail_campaign(
            self,
            campaign_id: int) -> MailCampaignDetail:
        """Get one mail campaign, piece by piece. Needs `reports:read`."""
        return cast(MailCampaignDetail, self._http.send("GET", f"/mail-campaigns/{part(campaign_id)}"))


class Transactions:
    def __init__(self, http: Http) -> None:
        self._http = http

    def all(
            self,
            *,
            status: Literal["open", "closed"] | None = None,
            limit: int | None = None) -> Iterator[Transaction]:
        """List the agent's own transactions, page after page. Needs `transactions:read`."""
        return self._http.pages("/transactions", {"status": status, "limit": limit})

    def list(
            self,
            *,
            status: Literal["open", "closed"] | None = None,
            limit: int | None = None,
            cursor: str | None = None) -> TransactionPage:
        """List the agent's own transactions. Needs `transactions:read`."""
        return cast(TransactionPage, self._http.send("GET", "/transactions", query={"status": status, "limit": limit, "cursor": cursor}))


class Events:
    def __init__(self, http: Http) -> None:
        self._http = http

    def list(
            self) -> EventList:
        """List upcoming Hub events. Needs `events:read`."""
        return cast(EventList, self._http.send("GET", "/events"))


class Classes:
    def __init__(self, http: Http) -> None:
        self._http = http

    def list(
            self) -> CeClassList:
        """List upcoming CE classes. Needs `classes:read`."""
        return cast(CeClassList, self._http.send("GET", "/classes"))


class Webhooks:
    def __init__(self, http: Http) -> None:
        self._http = http

    def create(
            self,
            *,
            url: str,
            events: list[str]) -> NewWebhook:
        """Add a webhook. Needs `webhooks:manage`.

        url: An https:// address of yours
        events: Any of: contact.created, contact.updated, contact.deleted, contact.stage_changed, contact.do_not_contact, text.received, text.sent, email.received, email.sent, note.created, task.created, task.updated, task.completed, task.deleted, deal.created, deal.updated, deal.deleted, appointment.created, appointment.updated, campaign.joined, campaign.completed, campaign.stopped
        """
        return cast(NewWebhook, self._http.send("POST", "/webhooks", body={"url": url, "events": events}))

    def delete(
            self,
            webhook_id: int) -> None:
        """Remove a webhook. Needs `webhooks:manage`."""
        self._http.send("DELETE", f"/webhooks/{part(webhook_id)}")

    def enable(
            self,
            webhook_id: int) -> Webhook:
        """Turn a webhook back on. Needs `webhooks:manage`."""
        return cast(Webhook, self._http.send("POST", f"/webhooks/{part(webhook_id)}/enable"))

    def test(
            self,
            webhook_id: int,
            *,
            idempotency_key: str | None = None) -> Ping:
        """Send a test notice. Needs `webhooks:manage`."""
        return cast(Ping, self._http.send("POST", f"/webhooks/{part(webhook_id)}/test", key=idempotency_key or new_key()))

    def deliveries_all(
            self,
            webhook_id: int,
            *,
            limit: int | None = None) -> Iterator[Delivery]:
        """See what was sent and what you answered, page after page. Needs `webhooks:manage`."""
        return self._http.pages(f"/webhooks/{part(webhook_id)}/deliveries", {"limit": limit})

    def deliveries(
            self,
            webhook_id: int,
            *,
            limit: int | None = None,
            cursor: str | None = None) -> DeliveryPage:
        """See what was sent and what you answered. Needs `webhooks:manage`."""
        return cast(DeliveryPage, self._http.send("GET", f"/webhooks/{part(webhook_id)}/deliveries", query={"limit": limit, "cursor": cursor}))

    def list(
            self) -> WebhookList:
        """List webhooks. Needs `webhooks:manage`."""
        return cast(WebhookList, self._http.send("GET", "/webhooks"))


class BlackSheepHub:
    """One agent's Hub. Make a key at theblacksheephub.com/developers."""

    def __init__(self, api_key: str, *, base_url: str = BASE_URL, timeout: float = 30,
                 max_retries: int = 2) -> None:
        http = Http(api_key, base_url=base_url, timeout=timeout,
                    max_retries=max_retries)
        self.account = Account(http)
        self.contacts = Contacts(http)
        self.groups = Groups(http)
        self.messages = Messages(http)
        self.notes = Notes(http)
        self.tasks = Tasks(http)
        self.reminders = Reminders(http)
        self.pipelines = Pipelines(http)
        self.deals = Deals(http)
        self.appointments = Appointments(http)
        self.campaigns = Campaigns(http)
        self.lists = Lists(http)
        self.homes = Homes(http)
        self.reports = Reports(http)
        self.transactions = Transactions(http)
        self.events = Events(http)
        self.classes = Classes(http)
        self.webhooks = Webhooks(http)
