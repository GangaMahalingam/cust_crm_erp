import frappe


def auto_create_lead_from_whatsapp(doc, method=None):
	"""Create a CRM Lead when an inbound WhatsApp Message has no matching Contact, Lead, or Deal."""
	if getattr(doc, "type", None) != "Incoming":
		return None

	if doc.get("reference_doctype") and doc.get("reference_name"):
		return None

	phone_number = doc.get("from") or doc.get("from_number")
	if not phone_number:
		return None

	try:
		matched = _find_existing_record(phone_number)
		if matched:
			doctype, name = matched
			doc.db_set(
				{"reference_doctype": doctype, "reference_name": name},
				update_modified=False,
			)
			doc.reference_doctype = doctype
			doc.reference_name = name
			_notify_crm_whatsapp(doc)
			return None

		lead = _create_whatsapp_lead(doc, phone_number)
		doc.db_set(
			{"reference_doctype": "CRM Lead", "reference_name": lead.name},
			update_modified=False,
		)
		doc.reference_doctype = "CRM Lead"
		doc.reference_name = lead.name
		_notify_crm_whatsapp(doc)
		return lead.name
	except Exception:
		frappe.log_error(
			frappe.get_traceback(),
			"cust_crm_erp: failed to auto-create CRM Lead from WhatsApp Message",
		)
		return None


def _find_existing_record(phone_number: str):
	try:
		from crm.integrations.api import find_contact_lead_or_deal_from_number

		name, doctype = find_contact_lead_or_deal_from_number(phone_number)
		if doctype and name is not None:
			return doctype, name
	except ImportError:
		pass
	return None


def _create_whatsapp_lead(doc, phone_number: str):
	if not frappe.db.exists("CRM Lead Source", "WhatsApp"):
		frappe.get_doc({"doctype": "CRM Lead Source", "source_name": "WhatsApp"}).insert(
			ignore_permissions=True
		)

	digits = "".join(ch for ch in str(phone_number) if ch.isdigit())
	display_name = (doc.get("profile_name") or "").strip() or (
		f"WhatsApp {digits[-4:]}" if len(digits) >= 4 else "WhatsApp Lead"
	)
	message_preview = (doc.get("message") or "").strip()[:140]

	lead_data = {
		"doctype": "CRM Lead",
		"first_name": display_name,
		"mobile_no": str(phone_number).strip(),
		"source": "WhatsApp",
		"status": "New" if frappe.db.exists("CRM Lead Status", "New") else None,
	}

	meta = frappe.get_meta("CRM Lead")
	if meta.has_field("custom_lead_title"):
		lead_data["custom_lead_title"] = f"WhatsApp enquiry – {display_name}"
	if meta.has_field("custom_product_interest") and message_preview:
		lead_data["custom_product_interest"] = message_preview
	if meta.has_field("custom_whatsapp_opt_in_status"):
		lead_data["custom_whatsapp_opt_in_status"] = "Opted In"

	default_owner = "executive@hazel.demo"
	if frappe.db.exists("User", {"name": default_owner, "enabled": 1}):
		lead_data["lead_owner"] = default_owner

	lead = frappe.get_doc(lead_data)
	lead.insert(ignore_permissions=True)
	return lead


def _notify_crm_whatsapp(doc):
	try:
		from crm.api.whatsapp import notify_agent

		frappe.publish_realtime(
			"whatsapp_message",
			{
				"reference_doctype": doc.reference_doctype,
				"reference_name": doc.reference_name,
			},
			doctype=doc.reference_doctype,
			docname=doc.reference_name,
		)
		notify_agent(doc)
	except Exception:
		pass
