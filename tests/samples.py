"""The code shown in the README and at theblacksheephub.com/developers/docs. Tested with the rest."""

import os

from blacksheep_hub import BlackSheepHub, HubError, verify_webhook


def connect():
    # sample: connect
    hub = BlackSheepHub(os.environ["HUB_API_KEY"])
    # sample end
    return hub


def read(hub):
    # sample: read
    for contact in hub.contacts.all(q="Garcia"):
        print(contact["first_name"], contact["phone"])
    # sample end


def write(hub):
    # sample: write
    contact = hub.contacts.create(first_name="Ana", email="ana@example.com")
    hub.tasks.create(title="Call Ana", contact_id=contact["id"], due_date="2027-03-04")
    hub.contacts.update(contact["id"], city="Waco", phone=None)  # None empties a value
    # sample end


def errors(hub):
    # sample: errors
    try:
        hub.contacts.get(404)
    except HubError as error:
        print(error.status, error.code, error.message, error.request_id)
    # sample end


def buy(hub):
    # sample: buy
    key = "order-1042"  # your own order number: send it again if you retry
    order = hub.lists.buy(7, max_leads=10, idempotency_key=key)
    print(order["bought"], order["cost_cents"])
    # sample end


def webhook(body, signature, secret):
    # sample: webhook
    # body: the raw request body. signature: the Hub-Signature header.
    event = verify_webhook(body, signature, secret)
    print(event["type"], event["data"]["id"])
    # sample end
    return event
