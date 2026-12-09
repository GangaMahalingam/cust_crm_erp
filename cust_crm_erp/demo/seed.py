import frappe
from frappe import _
from frappe.utils import add_days, get_last_day, now_datetime, nowdate

DEMO_USERS = [
	{
		"email": "manager@hazel.demo",
		"first_name": "Sales",
		"last_name": "Manager",
		"roles": ["Sales Manager", "Sales User"],
	},
	{
		"email": "executive@hazel.demo",
		"first_name": "Sales",
		"last_name": "Executive",
		"roles": ["Sales User"],
	},
	{
		"email": "owner@hazel.demo",
		"first_name": "Hazel",
		"last_name": "Owner",
		"roles": ["Sales Manager", "Sales User"],
	},
]

DEMO_ORGANIZATIONS = [
	{
		"organization_name": "Hazel",
		"industry": "Apparel & Accessories",
		"no_of_employees": "11-50",
		"currency": "INR",
	},
	{
		"organization_name": "Acme Retail",
		"industry": "Retail & Wholesale",
		"no_of_employees": "51-200",
		"currency": "INR",
	},
	{
		"organization_name": "TechNova",
		"industry": "Technology",
		"no_of_employees": "11-50",
		"currency": "INR",
	},
	{
		"organization_name": "HealthPlus",
		"industry": "Health Care",
		"no_of_employees": "11-50",
		"currency": "INR",
	},
	{
		"organization_name": "BuildCo",
		"industry": "Manufacturing",
		"no_of_employees": "51-200",
		"currency": "INR",
	},
]

DEMO_CONTACTS = [
	{
		"first_name": "Sarah",
		"last_name": "Mehta",
		"company_name": "Acme Retail",
		"mobile_no": "+91 90000 00001",
		"email": "sarah@acmedemo.com",
		"customer_type": "B2B",
	},
	{
		"first_name": "Rahul",
		"last_name": "Verma",
		"company_name": "TechNova",
		"mobile_no": "+91 90000 00002",
		"email": "rahul@technovademo.com",
		"customer_type": "B2B",
	},
	{
		"first_name": "Priya",
		"last_name": "Nair",
		"company_name": "HealthPlus",
		"mobile_no": "+91 90000 00003",
		"email": "priya@healthplusdemo.com",
		"customer_type": "D2C",
	},
	{
		"first_name": "Arjun",
		"last_name": "Patel",
		"company_name": "BuildCo",
		"mobile_no": "+91 90000 00004",
		"email": "arjun@buildcodemo.com",
		"customer_type": "B2B",
	},
	{
		"first_name": "Meera",
		"last_name": "Iyer",
		"company_name": "Individual customer",
		"mobile_no": "+91 90000 00005",
		"email": "meera@demo.com",
		"customer_type": "D2C",
	},
	{
		"first_name": "Ananya",
		"last_name": "Rao",
		"company_name": "Individual customer",
		"mobile_no": "+91 90000 00006",
		"email": "ananya@demo.com",
		"customer_type": "D2C",
	},
]

DEMO_LEADS = [
	{
		"lead_title": "Acme Retail CRM enquiry",
		"first_name": "Sarah",
		"last_name": "Mehta",
		"organization": "Acme Retail",
		"email": "sarah@acmedemo.com",
		"mobile_no": "+91 90000 00001",
		"source": "Website enquiry",
		"lead_owner": "executive@hazel.demo",
		"status": "Open",
		"product_interest": "CRM for retail sales team",
		"expected_order_value": 500000,
		"customer_type": "B2B",
		"follow_up_days": 2,
	},
	{
		"lead_title": "TechNova automation enquiry",
		"first_name": "Rahul",
		"last_name": "Verma",
		"organization": "TechNova",
		"email": "rahul@technovademo.com",
		"mobile_no": "+91 90000 00002",
		"source": "Cold outreach",
		"lead_owner": "executive@hazel.demo",
		"status": "Contacted",
		"product_interest": "Lead follow-up automation",
		"expected_order_value": 800000,
		"customer_type": "B2B",
		"follow_up_days": 1,
	},
	{
		"lead_title": "HealthPlus onboarding enquiry",
		"first_name": "Priya",
		"last_name": "Nair",
		"organization": "HealthPlus",
		"email": "priya@healthplusdemo.com",
		"mobile_no": "+91 90000 00003",
		"source": "Referral",
		"lead_owner": "manager@hazel.demo",
		"status": "Qualified",
		"product_interest": "Customer onboarding CRM",
		"expected_order_value": 350000,
		"customer_type": "D2C",
		"follow_up_days": 0,
	},
	{
		"lead_title": "BuildCo dealer enquiry",
		"first_name": "Arjun",
		"last_name": "Patel",
		"organization": "BuildCo",
		"email": "arjun@buildcodemo.com",
		"mobile_no": "+91 90000 00004",
		"source": "Exhibition / POS",
		"lead_owner": "executive@hazel.demo",
		"status": "Open",
		"product_interest": "Dealer management",
		"expected_order_value": 600000,
		"customer_type": "B2B",
		"follow_up_days": 3,
	},
	{
		"lead_title": "WhatsApp enquiry – Meera",
		"first_name": "Meera",
		"last_name": "Iyer",
		"organization": "",
		"email": "meera@demo.com",
		"mobile_no": "+91 90000 00005",
		"source": "WhatsApp",
		"lead_owner": "executive@hazel.demo",
		"status": "New",
		"product_interest": "Product enquiry",
		"expected_order_value": 250000,
		"customer_type": "D2C",
		"follow_up_days": 0,
	},
	{
		"lead_title": "WhatsApp enquiry – Ananya",
		"first_name": "Ananya",
		"last_name": "Rao",
		"organization": "",
		"email": "ananya@demo.com",
		"mobile_no": "+91 90000 00006",
		"source": "WhatsApp",
		"lead_owner": "executive@hazel.demo",
		"status": "New",
		"product_interest": "Price and availability",
		"expected_order_value": 150000,
		"customer_type": "D2C",
		"follow_up_days": 1,
	},
]


def _get_demo_deals():
	today = nowdate()
	month_end = str(get_last_day(today))
	next_month = add_days(month_end, 15)

	return [
		{
			"deal_title": "Acme Retail CRM implementation",
			"organization": "Acme Retail",
			"contact_email": "sarah@acmedemo.com",
			"amount": 500000,
			"status": "Qualified",
			"deal_owner": "executive@hazel.demo",
			"source": "Website enquiry",
			"customer_type": "B2B",
			"product_interest": "CRM for retail sales team",
			"expected_closure_date": month_end,
			"next_step": "Schedule product walkthrough with retail managers",
		},
		{
			"deal_title": "TechNova sales automation",
			"organization": "TechNova",
			"contact_email": "rahul@technovademo.com",
			"amount": 800000,
			"status": "Proposal Sent",
			"deal_owner": "manager@hazel.demo",
			"source": "Cold outreach",
			"customer_type": "B2B",
			"product_interest": "Lead follow-up automation",
			"expected_closure_date": month_end,
			"next_step": "Review commercial proposal and SLA terms",
		},
		{
			"deal_title": "HealthPlus onboarding CRM",
			"organization": "HealthPlus",
			"contact_email": "priya@healthplusdemo.com",
			"amount": 350000,
			"status": "Negotiation",
			"deal_owner": "executive@hazel.demo",
			"source": "Referral",
			"customer_type": "D2C",
			"product_interest": "Customer onboarding CRM",
			"expected_closure_date": month_end,
			"next_step": "Finalize annual subscription discount",
		},
		{
			"deal_title": "BuildCo dealer CRM",
			"organization": "BuildCo",
			"contact_email": "arjun@buildcodemo.com",
			"amount": 600000,
			"status": "New",
			"deal_owner": "executive@hazel.demo",
			"source": "Exhibition / POS",
			"customer_type": "B2B",
			"product_interest": "Dealer management",
			"expected_closure_date": next_month,
			"next_step": "Discovery call with regional dealer team",
		},
		{
			"deal_title": "Hazel Festive Kurta Wholesale",
			"organization": "Hazel",
			"contact_email": "meera@demo.com",
			"amount": 250000,
			"status": "Won",
			"deal_owner": "executive@hazel.demo",
			"source": "WhatsApp",
			"customer_type": "D2C",
			"product_interest": "Festive Kurta Wholesale",
			"expected_closure_date": today,
			"next_step": "Order confirmed via WhatsApp",
		},
		{
			"deal_title": "Metro Apparel Nightwear Pilot",
			"organization": "Hazel",
			"contact_email": "ananya@demo.com",
			"amount": 175000,
			"status": "Lost",
			"deal_owner": "manager@hazel.demo",
			"source": "Instagram / Meta",
			"customer_type": "D2C",
			"product_interest": "Cotton Nightwear Bulk Order",
			"expected_closure_date": today,
			"lost_reason": "Pricing",
			"lost_notes": "Customer deferred purchase until next seasonal launch.",
		},
	]


@frappe.whitelist()
def setup_demo_data(user_password: str | None = None, commit: bool = True):
	"""Idempotently configure CRM and seed all Hazel demo users, contacts, leads, deals, notes, and tasks."""
	from cust_crm_erp.crm_setup.config import setup_crm_configuration
	from cust_crm_erp.whatsapp.templates import seed_whatsapp_templates

	setup_crm_configuration()
	cleanup_test_records()
	setup_demo_users(user_password=user_password)
	seed_organizations()
	contacts = seed_contacts()
	leads = seed_leads()
	deals = seed_deals(contacts)
	seed_notes_and_tasks(leads, deals)
	templates = seed_whatsapp_templates()
	seed_whatsapp_messages(leads)
	if commit:
		frappe.db.commit()  # nosemgrep

	return {
		"contacts": contacts,
		"leads": leads,
		"deals": deals,
		"templates": templates,
	}


@frappe.whitelist()
def reset_demo_data():
	"""Remove seeded demo records (Contacts, Leads, Deals, Notes, Tasks) so setup_demo_data can re-seed cleanly."""
	frappe.only_for(["System Manager", "Sales Manager"], True)

	demo_emails = [c["email"] for c in DEMO_CONTACTS]
	lead_names = frappe.get_all("CRM Lead", filters={"email": ["in", demo_emails]}, pluck="name")
	deal_titles = [d["deal_title"] for d in _get_demo_deals()]
	deal_names = frappe.get_all(
		"CRM Deal", filters={"custom_deal_title": ["in", deal_titles]}, pluck="name"
	)

	for doctype, names in (("CRM Lead", lead_names), ("CRM Deal", deal_names)):
		if not names:
			continue
		for ref_dt in ("CRM Task", "FCRM Note", "WhatsApp Message"):
			if not frappe.db.exists("DocType", ref_dt):
				continue
			ref_names = frappe.get_all(
				ref_dt,
				filters={"reference_doctype": doctype, "reference_docname": ["in", names]},
				pluck="name",
			)
			for ref_name in ref_names:
				frappe.delete_doc(ref_dt, ref_name, ignore_permissions=True, force=True)

	for name in deal_names:
		frappe.delete_doc("CRM Deal", name, ignore_permissions=True, force=True)
	for name in lead_names:
		frappe.delete_doc("CRM Lead", name, ignore_permissions=True, force=True)

	contact_names = frappe.get_all("Contact", filters={"email_id": ["in", demo_emails]}, pluck="name")
	for name in contact_names:
		frappe.delete_doc("Contact", name, ignore_permissions=True, force=True)

	frappe.db.commit()  # nosemgrep
	return {"deleted_leads": len(lead_names), "deleted_deals": len(deal_names), "deleted_contacts": len(contact_names)}


def cleanup_test_records():
	"""Remove any leftover _Test records so the demo workspace stays clean."""
	for doctype, field in (
		("CRM Deal", "name"),
		("CRM Lead", "name"),
		("CRM Organization", "name"),
		("Contact", "name"),
		("CRM Task", "title"),
		("FCRM Note", "title"),
	):
		if not frappe.db.exists("DocType", doctype):
			continue
		names = frappe.get_all(doctype, filters={field: ["like", "_Test%"]}, pluck="name")
		for name in names:
			frappe.delete_doc(doctype, name, ignore_permissions=True, force=True)


def setup_demo_users(user_password: str | None = None):
	"""Create Hazel demo users with CRM roles."""
	created = []
	for cfg in DEMO_USERS:
		email = cfg["email"]
		if frappe.db.exists("User", email):
			user = frappe.get_doc("User", email)
		else:
			user = frappe.get_doc(
				{
					"doctype": "User",
					"email": email,
					"first_name": cfg["first_name"],
					"last_name": cfg["last_name"],
					"enabled": 1,
					"send_welcome_email": 0,
					"user_type": "System User",
				}
			)
			if user_password:
				user.new_password = user_password
			user.insert(ignore_permissions=True)
			created.append(email)

		existing_roles = {r.role for r in user.roles}
		missing_roles = [role for role in cfg["roles"] if role not in existing_roles and frappe.db.exists("Role", role)]
		if missing_roles:
			user.add_roles(*missing_roles)

	return created


def seed_organizations():
	"""Create Hazel and demo customer CRM Organization records."""
	names = []
	for org in DEMO_ORGANIZATIONS:
		name = org["organization_name"]
		if not frappe.db.exists("CRM Organization", name):
			payload = {"doctype": "CRM Organization", **org}
			if payload.get("industry") and not frappe.db.exists("CRM Industry", payload["industry"]):
				payload.pop("industry")
			frappe.get_doc(payload).insert(ignore_permissions=True)
		names.append(name)
	return names


def seed_contacts():
	"""Create the 6 demo Contacts and return {email: contact_name}."""
	contact_map = {}
	for cfg in DEMO_CONTACTS:
		existing = frappe.db.get_value("Contact", {"email_id": cfg["email"]}, "name")
		if existing:
			contact_map[cfg["email"]] = existing
			continue

		doc = frappe.get_doc(
			{
				"doctype": "Contact",
				"first_name": cfg["first_name"],
				"last_name": cfg["last_name"],
				"company_name": cfg["company_name"],
				"custom_customer_type": cfg["customer_type"],
				"custom_whatsapp_opt_in_status": "Opted In",
				"email_ids": [{"email_id": cfg["email"], "is_primary": 1}],
				"phone_nos": [{"phone": cfg["mobile_no"], "is_primary_mobile_no": 1}],
			}
		)
		doc.insert(ignore_permissions=True)
		contact_map[cfg["email"]] = doc.name
	return contact_map


def seed_leads():
	"""Create the 6 demo CRM Lead records."""
	today = nowdate()
	lead_names = {}
	for cfg in DEMO_LEADS:
		existing = frappe.db.get_value("CRM Lead", {"email": cfg["email"]}, "name")
		if existing:
			lead_names[cfg["email"]] = existing
			continue

		owner = cfg["lead_owner"] if frappe.db.exists("User", cfg["lead_owner"]) else "Administrator"
		follow_up_date = add_days(today, cfg["follow_up_days"])
		close_date = add_days(today, 14)

		doc = frappe.get_doc(
			{
				"doctype": "CRM Lead",
				"first_name": cfg["first_name"],
				"last_name": cfg["last_name"],
				"organization": cfg["organization"],
				"email": cfg["email"],
				"mobile_no": cfg["mobile_no"],
				"source": cfg["source"],
				"lead_owner": owner,
				"status": cfg["status"],
				"custom_lead_title": cfg["lead_title"],
				"custom_product_interest": cfg["product_interest"],
				"custom_expected_order_value": cfg["expected_order_value"],
				"custom_expected_close_date": close_date,
				"custom_next_follow_up_date": follow_up_date,
				"custom_customer_type": cfg["customer_type"],
				"custom_whatsapp_opt_in_status": "Opted In",
			}
		)
		doc.insert(ignore_permissions=True)
		lead_names[cfg["email"]] = doc.name
	return lead_names


def seed_deals(contacts):
	"""Create the demo CRM Deal pipeline records (4 active + 1 Won + 1 Lost)."""
	deal_names = {}
	for cfg in _get_demo_deals():
		existing = frappe.db.get_value(
			"CRM Deal", {"custom_deal_title": cfg["deal_title"]}, "name"
		)
		if existing:
			deal_names[cfg["deal_title"]] = existing
			continue

		owner = cfg["deal_owner"] if frappe.db.exists("User", cfg["deal_owner"]) else "Administrator"
		contact_name = contacts.get(cfg["contact_email"])
		lost_reason = cfg.get("lost_reason")
		if lost_reason and not frappe.db.exists("CRM Lost Reason", lost_reason):
			frappe.get_doc({"doctype": "CRM Lost Reason", "lost_reason": lost_reason}).insert(
				ignore_permissions=True
			)

		payload = {
			"doctype": "CRM Deal",
			"organization": cfg["organization"],
			"status": cfg["status"],
			"deal_owner": owner,
			"currency": "INR" if frappe.db.exists("Currency", "INR") else None,
			"expected_deal_value": cfg["amount"],
			"deal_value": cfg["amount"],
			"expected_closure_date": cfg["expected_closure_date"],
			"source": cfg.get("source"),
			"next_step": cfg.get("next_step"),
			"custom_deal_title": cfg["deal_title"],
			"custom_product_interest": cfg.get("product_interest"),
			"custom_expected_order_value": cfg["amount"],
			"custom_next_follow_up_date": nowdate(),
			"custom_customer_type": cfg.get("customer_type"),
			"custom_whatsapp_opt_in_status": "Opted In",
		}
		if lost_reason:
			payload["lost_reason"] = lost_reason
			payload["lost_notes"] = cfg.get("lost_notes")
		if contact_name:
			payload["contact"] = contact_name
			payload["contacts"] = [{"contact": contact_name, "is_primary": 1}]

		doc = frappe.get_doc(payload)
		doc.insert(ignore_permissions=True)
		deal_names[cfg["deal_title"]] = doc.name
	return deal_names


def seed_notes_and_tasks(leads, deals):
	"""Add starter Notes and Follow-up Tasks on key demo records."""
	meera_lead = leads.get("meera@demo.com")
	if meera_lead and not frappe.db.exists(
		"FCRM Note", {"reference_doctype": "CRM Lead", "reference_docname": meera_lead}
	):
		frappe.get_doc(
			{
				"doctype": "FCRM Note",
				"title": "Initial WhatsApp Enquiry",
				"content": "<p>Customer enquired via WhatsApp about product availability and wholesale pricing.</p>",
				"reference_doctype": "CRM Lead",
				"reference_docname": meera_lead,
			}
		).insert(ignore_permissions=True)

	if meera_lead and not frappe.db.exists(
		"CRM Task", {"reference_doctype": "CRM Lead", "reference_docname": meera_lead}
	):
		frappe.get_doc(
			{
				"doctype": "CRM Task",
				"title": "Call customer tomorrow at 11 AM",
				"priority": "High",
				"status": "Todo",
				"assigned_to": "executive@hazel.demo"
				if frappe.db.exists("User", "executive@hazel.demo")
				else "Administrator",
				"due_date": now_datetime(),
				"reference_doctype": "CRM Lead",
				"reference_docname": meera_lead,
				"description": "<p>Follow up on WhatsApp enquiry and share catalog + pricing.</p>",
			}
		).insert(ignore_permissions=True)

	acme_deal = deals.get("Acme Retail CRM implementation")
	if acme_deal and not frappe.db.exists(
		"FCRM Note", {"reference_doctype": "CRM Deal", "reference_docname": acme_deal}
	):
		frappe.get_doc(
			{
				"doctype": "FCRM Note",
				"title": "Discovery Summary",
				"content": "<p>Acme Retail wants a 5-user CRM pipeline with WhatsApp notifications.</p>",
				"reference_doctype": "CRM Deal",
				"reference_docname": acme_deal,
			}
		).insert(ignore_permissions=True)


def seed_whatsapp_messages(leads=None):
	"""Seed sample 2-way WhatsApp messages on WhatsApp demo leads when frappe_whatsapp is installed."""
	if not frappe.db.exists("DocType", "WhatsApp Message"):
		return []

	from cust_crm_erp.whatsapp.templates import ensure_demo_whatsapp_account

	account_name = ensure_demo_whatsapp_account()
	if not account_name:
		return []

	if leads is None:
		leads = {
			email: frappe.db.get_value("CRM Lead", {"email": email}, "name")
			for email in ("meera@demo.com", "ananya@demo.com")
		}

	conversations = [
		(
			leads.get("meera@demo.com"),
			"+91 90000 00005",
			"Meera Iyer",
			[
				{
					"type": "Incoming",
					"from": "+91 90000 00005",
					"profile_name": "Meera Iyer",
					"message": "Hi, I saw your product online. Can you share the price and availability?",
					"status": "received",
					"message_id": "demo-wamid-meera-1",
				},
				{
					"type": "Outgoing",
					"to": "+91 90000 00005",
					"message": "Hi Meera, thank you for contacting us! Our catalog is available — would you like pricing for retail or bulk orders?",
					"status": "read",
					"message_id": "demo-wamid-meera-2",
				},
				{
					"type": "Incoming",
					"from": "+91 90000 00005",
					"profile_name": "Meera Iyer",
					"message": "Interested in a quick product demo and pricing for 50 units.",
					"status": "received",
					"message_id": "demo-wamid-meera-3",
				},
			],
		),
		(
			leads.get("ananya@demo.com"),
			"+91 90000 00006",
			"Ananya Rao",
			[
				{
					"type": "Incoming",
					"from": "+91 90000 00006",
					"profile_name": "Ananya Rao",
					"message": "Hello! Could you share the latest price list and delivery timeline?",
					"status": "received",
					"message_id": "demo-wamid-ananya-1",
				},
			],
		),
	]

	created = []
	for lead_name, _phone, _profile, msgs in conversations:
		if not lead_name:
			continue
		if frappe.db.exists(
			"WhatsApp Message", {"reference_doctype": "CRM Lead", "reference_name": lead_name}
		):
			continue
		for item in msgs:
			doc = frappe.get_doc(
				{
					"doctype": "WhatsApp Message",
					"whatsapp_account": account_name,
					"reference_doctype": "CRM Lead",
					"reference_name": lead_name,
					"content_type": "text",
					"message_type": "Manual",
					"label": item.get("profile_name") or "CRM Team",
					**item,
				}
			)
			doc.set_new_name()
			doc.db_insert()
			created.append(doc.name)

	return created
