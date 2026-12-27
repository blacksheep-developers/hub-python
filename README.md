# The Black Sheep Hub API for Python

Work with one StepStone agent's CRM: contacts, tasks, deals, appointments, campaigns and lead lists.

[Documentation](https://theblacksheephub.com/developers/docs) · [Get a key](https://theblacksheephub.com/developers)

## Install

```bash
pip install blacksheep-hub
```

Needs Python 3.10 or newer.

## Use it

```python
from blacksheep_hub import BlackSheepHub, HubError, verify_webhook

hub = BlackSheepHub(os.environ["HUB_API_KEY"])

for contact in hub.contacts.all(q="Garcia"):
    print(contact["first_name"], contact["phone"])
```

A `bsk_test_` key works with made-up data. A `bsk_live_` key works with the agent's real CRM, once the agent and StepStone have approved your app. Keep keys on your server, never in a web page or a phone app.

## Add and change

```python
contact = hub.contacts.create(first_name="Ana", email="ana@example.com")
hub.tasks.create(title="Call Ana", contact_id=contact["id"], due_date="2027-03-04")
hub.contacts.update(contact["id"], city="Waco", phone=None)  # None empties a value
```

## Errors

```python
try:
    hub.contacts.get(404)
except HubError as error:
    print(error.status, error.code, error.message, error.request_id)
```

Calls that are safe to repeat are tried up to two more times when the Hub is busy or cannot be reached.

## Buying leads

```python
key = "order-1042"  # your own order number: send it again if you retry
order = hub.lists.buy(7, max_leads=10, idempotency_key=key)
print(order["bought"], order["cost_cents"])
```

This spends the agent's money. The key makes sure one order is placed once, however many times you send it.

## Webhooks

```python
# body: the raw request body. signature: the Hub-Signature header.
event = verify_webhook(body, signature, secret)
print(event["type"], event["data"]["id"])
```

An error here means the notice did not come from the Hub: answer 400 and ignore it.

## Changing this library

It is made from the API's own description, so changes made here are overwritten. Tell us about a problem in Issues. MIT license.
