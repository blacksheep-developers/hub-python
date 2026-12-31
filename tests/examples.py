"""Made by sdks/generate.py from the API description. Change that, not this."""

from blacksheep_hub import BlackSheepHub


def examples(hub: BlackSheepHub) -> None:
    # all reads every page. list reads one.
    for contact in hub.contacts.all():
        print(contact["id"], contact["first_name"])
    contact = hub.contacts.create(
        first_name="Ana",
        last_name="Garcia",
        email="ana@example.com",
    )
    print(contact["id"], contact["first_name"])
    contact = hub.contacts.get(4021)
    print(contact["id"], contact["first_name"])
    contact = hub.contacts.update(4021, last_name="Garcia")
    print(contact["id"], contact["first_name"])
    hub.contacts.delete(4021)
    contact = hub.contacts.merge(4021, duplicate_id=4022)
    print(contact["id"], contact["first_name"])
    for group in hub.groups.list()["data"]:
        print(group["id"], group["name"])
    group = hub.groups.create(name="Spring sellers", description="Ask about the roof")
    print(group["id"], group["name"])
    group = hub.groups.get(7)
    print(group["id"], group["name"])
    hub.groups.delete(7)
    group = hub.groups.add_contacts(7, contact_ids=[4021])
    print(group["id"], group["name"])
    hub.groups.remove_contact(7, 4021)
    for note in hub.notes.list(4021)["data"]:
        print(note["id"], note["text"])
    note = hub.notes.create(4021, text="Left a voicemail", pinned=False)
    print(note["id"], note["text"])
    # all reads every page. list reads one.
    for message in hub.messages.all(4021):
        print(message["id"], message["text"])
    message = hub.messages.send(
        4021,
        channel="text",
        text="Is Thursday at 2 still good?",
        idempotency_key="order-1042",
    )
    print(message["id"], message["text"])
    # all reads every page. list reads one.
    for task in hub.tasks.all():
        print(task["id"], task["title"])
    task = hub.tasks.create(
        title="Call Ana",
        description="Ask about the roof",
        due_date="2027-03-04",
    )
    print(task["id"], task["title"])
    for person in hub.tasks.people()["data"]:
        print(person["id"], person["name"])
    task = hub.tasks.get(7)
    print(task["id"], task["title"])
    task = hub.tasks.update(7, description="Ask about the roof")
    print(task["id"], task["title"])
    hub.tasks.delete(7)
    # all reads every page. list reads one.
    for reminder in hub.reminders.all():
        print(reminder["id"], reminder["title"])
    reminder = hub.reminders.create(
        title="Call Ana",
        remind_at="2027-03-04T14:30:00-06:00",
        description="Ask about the roof",
        contact_id=4021,
    )
    print(reminder["id"], reminder["title"])
    reminder = hub.reminders.get(7)
    print(reminder["id"], reminder["title"])
    reminder = hub.reminders.update(7, title="Call Ana")
    print(reminder["id"], reminder["title"])
    hub.reminders.delete(7)
    for pipeline in hub.pipelines.list()["data"]:
        print(pipeline["id"], pipeline["name"])
    # all reads every page. list reads one.
    for deal in hub.deals.all():
        print(deal["id"], deal["title"])
    deal = hub.deals.create(
        title="100 Sample St",
        description="Listing for Ana Garcia",
        deal_type="Listing",
    )
    print(deal["id"], deal["title"])
    deal = hub.deals.get(7)
    print(deal["id"], deal["title"])
    deal = hub.deals.update(7, description="Listing for Ana Garcia")
    print(deal["id"], deal["title"])
    hub.deals.delete(7)
    # all reads every page. list reads one.
    for appointment in hub.appointments.all():
        print(appointment["id"], appointment["status"])
    appointment = hub.appointments.create(
        contact_id=4021,
        starts_at="2027-03-04T14:30:00-06:00",
        place="100 Sample St",
        note="Bring the listing packet",
    )
    print(appointment["id"], appointment["status"])
    appointment = hub.appointments.get(7)
    print(appointment["id"], appointment["status"])
    appointment = hub.appointments.move(7, starts_at="2027-03-04T14:30:00-06:00")
    print(appointment["id"], appointment["status"])
    appointment = hub.appointments.cancel(7)
    print(appointment["id"], appointment["status"])
    for campaign in hub.campaigns.list()["data"]:
        print(campaign["id"], campaign["name"])
    # list_contacts_all reads every page. list_contacts reads one.
    for member in hub.campaigns.list_contacts_all(7):
        print(member["contact_id"], member["status"])
    member = hub.campaigns.add_contact(7, contact_id=4021)
    print(member["contact_id"], member["status"])
    hub.campaigns.stop_contact(7, 4021)
    for lead_list in hub.lists.list()["data"]:
        print(lead_list["id"], lead_list["name"])
    # list_contacts_all reads every page. list_contacts reads one.
    for contact in hub.lists.list_contacts_all(7):
        print(contact["id"], contact["first_name"])
    order = hub.lists.buy(7, max_leads=10, idempotency_key="order-1042")
    print(order["bought"], order["cost_cents"])
    analysis = hub.homes.analyze_deal(
        address="100 Sample St, Austin, TX 78701",
        price_cents=17000000,
        arv_cents=41000000,
    )
    print(analysis["best_plan"], analysis["condition"])
    record = hub.homes.get_property_record(
        address="100 Sample St, Austin, TX 78701",
        zip="78701",
    )
    print(record["owner_name"], record["year_built"])
    me = hub.account.me()
    print(me["app"], me["mode"])
    profile = hub.account.profile()
    print(profile["name"], profile["email"])
    # all reads every page. list reads one.
    for transaction in hub.transactions.all():
        print(transaction["id"], transaction["status"])
    for hub_event in hub.events.list()["data"]:
        print(hub_event["id"], hub_event["title"])
    for ce_class in hub.classes.list()["data"]:
        print(ce_class["id"], ce_class["name"])
    report = hub.reports.kpis()
    print(report["from_month"], report["to_month"])
    for row in hub.reports.marketing()["data"]:
        print(row["name"], row["profit_cents"])
    # mail_campaigns_all reads every page. mail_campaigns reads one.
    for mail_campaign in hub.reports.mail_campaigns_all():
        print(mail_campaign["name"], mail_campaign["responses"])
    mail_campaign = hub.reports.mail_campaign(7)
    print(mail_campaign["name"], mail_campaign["responses"])
    for webhook in hub.webhooks.list()["data"]:
        print(webhook["id"], webhook["status"])
    webhook = hub.webhooks.create(
        url="https://example.com/hub-webhook",
        events=["contact.created", "task.completed"],
    )
    print(webhook["id"], webhook["secret"])
    hub.webhooks.delete(7)
    webhook = hub.webhooks.enable(7)
    print(webhook["id"], webhook["status"])
    ping = hub.webhooks.test(7)
    print(ping["event_id"])
    # deliveries_all reads every page. deliveries reads one.
    for delivery in hub.webhooks.deliveries_all(7):
        print(delivery["event"], delivery["status"])
