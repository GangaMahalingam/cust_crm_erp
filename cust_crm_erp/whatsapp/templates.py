import frappe

DEMO_WHATSAPP_ACCOUNT = {
	"account_name": "CRM Demo WhatsApp",
	"status": "Active",
	"url": "https://graph.facebook.com",
	"version": "v21.0",
	"phone_id": "DEMO_PHONE_NUMBER_ID",
	"business_id": "DEMO_WABA_ID",
	"app_id": "DEMO_META_APP_ID",
	"token": "DEMO_ACCESS_TOKEN",
	"webhook_verify_token": "crm_demo_verify_token",
	"is_default_incoming": 1,
	"is_default_outgoing": 1,
	"allow_auto_read_receipt": 1,
}

WHATSAPP_TEMPLATES = [
	{
		"template_name": "hazel_welcome_enquiry",
		"actual_name": "hazel_welcome_enquiry",
		"category": "UTILITY",
		"language": "en",
		"language_code": "en",
		"template": "Hi {{1}}, thank you for contacting us. Our team will assist you shortly.",
		"sample_values": "Meera",
		"status": "APPROVED",
	},
	{
		"template_name": "hazel_demo_scheduling",
		"actual_name": "hazel_demo_scheduling",
		"category": "UTILITY",
		"language": "en",
		"language_code": "en",
		"template": "Hi {{1}}, would you like to schedule a CRM demo? Please reply with a convenient time.",
		"sample_values": "Meera",
		"status": "APPROVED",
	},
	{
		"template_name": "hazel_follow_up",
		"actual_name": "hazel_follow_up",
		"category": "UTILITY",
		"language": "en",
		"language_code": "en",
		"template": "Hi {{1}}, following up on your enquiry. Would you like more details or a demo?",
		"sample_values": "Meera",
		"status": "APPROVED",
	},
]


def ensure_demo_whatsapp_account():
	"""Ensure an active default WhatsApp Account and WhatsApp Settings exist so CRM's WhatsApp tab is enabled."""
	if not frappe.db.exists("DocType", "WhatsApp Account") or not frappe.db.exists(
		"DocType", "WhatsApp Settings"
	):
		return None

	existing_outgoing = frappe.db.get_single_value("WhatsApp Settings", "default_outgoing_account")
	if existing_outgoing and frappe.db.get_value("WhatsApp Account", existing_outgoing, "status") == "Active":
		return existing_outgoing

	account_name = DEMO_WHATSAPP_ACCOUNT["account_name"]
	if not frappe.db.exists("WhatsApp Account", account_name):
		doc = frappe.get_doc({"doctype": "WhatsApp Account", **DEMO_WHATSAPP_ACCOUNT})
		doc.insert(ignore_permissions=True)
	else:
		doc = frappe.get_doc("WhatsApp Account", account_name)
		if doc.status != "Active" or not doc.is_default_outgoing or not doc.is_default_incoming:
			doc.status = "Active"
			doc.is_default_outgoing = 1
			doc.is_default_incoming = 1
			doc.save(ignore_permissions=True)

	settings = frappe.get_single("WhatsApp Settings")
	changed = False
	if not settings.default_incoming_account:
		settings.default_incoming_account = account_name
		changed = True
	if not settings.default_outgoing_account:
		settings.default_outgoing_account = account_name
		changed = True
	if changed:
		settings.save(ignore_permissions=True)

	try:
		from crm.api.whatsapp import add_roles

		add_roles()
	except Exception:
		pass

	frappe.clear_cache()
	return account_name


@frappe.whitelist()
def seed_whatsapp_templates():
	"""Idempotently seed demo WhatsApp templates when frappe_whatsapp is installed."""
	if not frappe.db.exists("DocType", "WhatsApp Templates"):
		return []

	account_name = ensure_demo_whatsapp_account()
	meta = frappe.get_meta("WhatsApp Templates")
	created = []

	for tpl in WHATSAPP_TEMPLATES:
		name_field = "template_name" if meta.has_field("template_name") else "actual_name"
		if frappe.db.exists("WhatsApp Templates", {name_field: tpl[name_field]}):
			continue

		payload = {"doctype": "WhatsApp Templates"}
		for fieldname, value in tpl.items():
			if meta.has_field(fieldname):
				payload[fieldname] = value

		if meta.has_field("whatsapp_account") and account_name and not payload.get("whatsapp_account"):
			payload["whatsapp_account"] = account_name

		doc = frappe.get_doc(payload)
		if not doc.language_code:
			doc.language_code = "en"
		if not doc.name:
			doc.name = f"{doc.template_name}-{doc.language_code}"
		# Use db_insert so offline demo setup doesn't fail calling Meta's template submission endpoint
		doc.db_insert()
		created.append(doc.name)

	return created
