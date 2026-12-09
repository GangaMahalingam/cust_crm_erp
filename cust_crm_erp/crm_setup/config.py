import json

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

LEAD_SOURCES = [
	"WhatsApp",
	"Website enquiry",
	"Instagram / Meta",
	"Referral",
	"Exhibition / POS",
	"Cold outreach",
]

LEAD_STATUSES = [
	{"lead_status": "New", "color": "gray", "type": "Open", "position": 1},
	{"lead_status": "Open", "color": "blue", "type": "Open", "position": 2},
	{"lead_status": "Contacted", "color": "orange", "type": "Ongoing", "position": 3},
	{"lead_status": "Qualified", "color": "green", "type": "Won", "position": 4},
	{"lead_status": "Converted", "color": "teal", "type": "Won", "position": 5},
	{"lead_status": "Unqualified", "color": "red", "type": "Lost", "position": 6},
	{"lead_status": "Junk", "color": "purple", "type": "Lost", "position": 7},
]

DEAL_STATUSES = [
	{"deal_status": "New", "color": "gray", "type": "Open", "probability": 10, "position": 1},
	{"deal_status": "Contacted", "color": "blue", "type": "Ongoing", "probability": 20, "position": 2},
	{"deal_status": "Qualified", "color": "cyan", "type": "Ongoing", "probability": 35, "position": 3},
	{"deal_status": "Demo Scheduled", "color": "orange", "type": "Ongoing", "probability": 50, "position": 4},
	{"deal_status": "Proposal Sent", "color": "violet", "type": "Ongoing", "probability": 70, "position": 5},
	{"deal_status": "Negotiation", "color": "yellow", "type": "Ongoing", "probability": 85, "position": 6},
	{"deal_status": "Won", "color": "green", "type": "Won", "probability": 100, "position": 7},
	{"deal_status": "Lost", "color": "red", "type": "Lost", "probability": 0, "position": 8},
]

LEGACY_DEFAULT_DEAL_STATUSES = [
	"Qualification",
	"Demo/Making",
	"Proposal/Quotation",
	"Ready to Close",
]

CUSTOM_FIELDS = {
	"CRM Lead": [
		{
			"fieldname": "custom_lead_title",
			"fieldtype": "Data",
			"label": "Lead Title",
			"in_list_view": 1,
			"insert_after": "lead_name",
		},
		{
			"fieldname": "custom_product_interest",
			"fieldtype": "Small Text",
			"label": "Product Interest",
			"insert_after": "source",
		},
		{
			"fieldname": "custom_expected_order_value",
			"fieldtype": "Currency",
			"label": "Expected Order Value",
			"insert_after": "custom_product_interest",
		},
		{
			"fieldname": "custom_expected_close_date",
			"fieldtype": "Date",
			"label": "Expected Close Date",
			"insert_after": "custom_expected_order_value",
		},
		{
			"fieldname": "custom_next_follow_up_date",
			"fieldtype": "Date",
			"label": "Next Follow-up Date",
			"insert_after": "custom_expected_close_date",
		},
		{
			"fieldname": "custom_customer_type",
			"fieldtype": "Select",
			"label": "Customer Type",
			"options": "\nD2C\nB2B\nExhibition\nMarketplace",
			"insert_after": "custom_next_follow_up_date",
		},
		{
			"fieldname": "custom_whatsapp_opt_in_status",
			"fieldtype": "Select",
			"label": "WhatsApp Opt-in Status",
			"options": "\nOpted In\nPending\nOpted Out",
			"default": "Opted In",
			"insert_after": "custom_customer_type",
		},
	],
	"CRM Deal": [
		{
			"fieldname": "custom_deal_title",
			"fieldtype": "Data",
			"label": "Deal Title",
			"in_list_view": 1,
			"insert_after": "organization",
		},
		{
			"fieldname": "custom_product_interest",
			"fieldtype": "Small Text",
			"label": "Product Interest",
			"insert_after": "source",
		},
		{
			"fieldname": "custom_expected_order_value",
			"fieldtype": "Currency",
			"label": "Expected Order Value",
			"options": "currency",
			"insert_after": "expected_deal_value",
		},
		{
			"fieldname": "custom_next_follow_up_date",
			"fieldtype": "Date",
			"label": "Next Follow-up Date",
			"insert_after": "expected_closure_date",
		},
		{
			"fieldname": "custom_customer_type",
			"fieldtype": "Select",
			"label": "Customer Type",
			"options": "\nD2C\nB2B\nExhibition\nMarketplace",
			"insert_after": "custom_next_follow_up_date",
		},
		{
			"fieldname": "custom_whatsapp_opt_in_status",
			"fieldtype": "Select",
			"label": "WhatsApp Opt-in Status",
			"options": "\nOpted In\nPending\nOpted Out",
			"default": "Opted In",
			"insert_after": "custom_customer_type",
		},
	],
	"Contact": [
		{
			"fieldname": "custom_customer_type",
			"fieldtype": "Select",
			"label": "Customer Type",
			"options": "\nD2C\nB2B\nExhibition\nMarketplace",
			"insert_after": "company_name",
		},
		{
			"fieldname": "custom_whatsapp_opt_in_status",
			"fieldtype": "Select",
			"label": "WhatsApp Opt-in Status",
			"options": "\nOpted In\nPending\nOpted Out",
			"default": "Opted In",
			"insert_after": "custom_customer_type",
		},
	],
}

LAYOUT_FIELDS_BY_DOCTYPE = {
	"CRM Lead": [
		"custom_lead_title",
		"custom_product_interest",
		"custom_expected_order_value",
		"custom_expected_close_date",
		"custom_next_follow_up_date",
		"custom_customer_type",
		"custom_whatsapp_opt_in_status",
	],
	"CRM Deal": [
		"custom_deal_title",
		"custom_product_interest",
		"custom_expected_order_value",
		"expected_closure_date",
		"custom_next_follow_up_date",
		"custom_customer_type",
		"custom_whatsapp_opt_in_status",
	],
	"Contact": [
		"custom_customer_type",
		"custom_whatsapp_opt_in_status",
	],
}

SAVED_VIEWS = [
	{
		"label": "My Open Leads",
		"dt": "CRM Lead",
		"route_name": "Leads",
		"type": "list",
		"icon": "user",
		"filters": {
			"lead_owner": ["=", "@me"],
			"status": ["not in", ["Converted", "Unqualified", "Junk"]],
		},
		"order_by": "modified desc",
	},
	{
		"label": "WhatsApp Leads",
		"dt": "CRM Lead",
		"route_name": "Leads",
		"type": "list",
		"icon": "message-circle",
		"filters": {
			"source": ["=", "WhatsApp"],
		},
		"order_by": "modified desc",
	},
	{
		"label": "Hot Deals",
		"dt": "CRM Deal",
		"route_name": "Deals",
		"type": "list",
		"icon": "flame",
		"filters": {
			"status": ["in", ["Qualified", "Demo Scheduled", "Proposal Sent", "Negotiation"]],
		},
		"order_by": "modified desc",
	},
	{
		"label": "Deals Closing This Month",
		"dt": "CRM Deal",
		"route_name": "Deals",
		"type": "list",
		"icon": "calendar",
		"filters": {
			"expected_closure_date": ["timespan", "this month"],
		},
		"order_by": "expected_closure_date asc",
	},
	{
		"label": "Unassigned Leads",
		"dt": "CRM Lead",
		"route_name": "Leads",
		"type": "list",
		"icon": "user-x",
		"filters": {
			"lead_owner": ["is", "not set"],
		},
		"order_by": "modified desc",
	},
	{
		"label": "Follow-ups Due Today",
		"dt": "CRM Lead",
		"route_name": "Leads",
		"type": "list",
		"icon": "clock",
		"filters": {
			"custom_next_follow_up_date": ["timespan", "today"],
		},
		"order_by": "modified desc",
	},
]


def setup_crm_configuration():
	"""Idempotently apply all Hazel CRM demo configuration."""
	configure_organization_and_currency()
	configure_lead_sources()
	configure_lead_statuses()
	configure_deal_statuses()
	configure_custom_fields()
	configure_fields_layout()
	configure_saved_views()


def configure_organization_and_currency():
	"""Configure Hazel brand settings, country (India), and base currency (INR)."""
	if frappe.db.exists("Currency", "INR") and not frappe.db.get_value("Currency", "INR", "enabled"):
		frappe.db.set_value("Currency", "INR", "enabled", 1)

	if frappe.db.exists("Country", "India"):
		if not frappe.db.get_single_value("System Settings", "country"):
			frappe.db.set_single_value("System Settings", "country", "India")
		if not frappe.db.get_single_value("System Settings", "time_zone"):
			frappe.db.set_single_value("System Settings", "time_zone", "Asia/Kolkata")
		if not frappe.db.get_single_value("System Settings", "language"):
			frappe.db.set_single_value("System Settings", "language", "en")
		if not frappe.db.get_single_value("System Settings", "setup_complete"):
			frappe.db.set_single_value("System Settings", "setup_complete", 1)

	if frappe.db.exists("DocType", "FCRM Settings"):
		fcrm_settings = frappe.get_single("FCRM Settings")
		changed = False
		if fcrm_settings.brand_name in (None, "", "Hazel"):
			fcrm_settings.brand_name = "CRM"
			changed = True
		if frappe.db.exists("Currency", "INR") and fcrm_settings.currency != "INR":
			fcrm_settings.currency = "INR"
			changed = True
		if fcrm_settings.meta.has_field("setup_completed") and not fcrm_settings.get("setup_completed"):
			fcrm_settings.setup_completed = 1
			changed = True
		if changed:
			fcrm_settings.save(ignore_permissions=True)


def configure_lead_sources():
	"""Ensure all demo CRM Lead Source master records exist."""
	for source in LEAD_SOURCES:
		if not frappe.db.exists("CRM Lead Source", source):
			frappe.get_doc({"doctype": "CRM Lead Source", "source_name": source}).insert(
				ignore_permissions=True
			)


def configure_lead_statuses():
	"""Ensure demo CRM Lead Status records exist (including Open and New)."""
	for cfg in LEAD_STATUSES:
		name = cfg["lead_status"]
		if frappe.db.exists("CRM Lead Status", name):
			continue
		frappe.get_doc({"doctype": "CRM Lead Status", **cfg}).insert(ignore_permissions=True)


def configure_deal_statuses():
	"""Configure the 8-stage CRM Deal Status pipeline and clean unused legacy defaults."""
	for cfg in DEAL_STATUSES:
		name = cfg["deal_status"]
		if frappe.db.exists("CRM Deal Status", name):
			doc = frappe.get_doc("CRM Deal Status", name)
			doc.update(cfg)
			doc.save(ignore_permissions=True)
		else:
			frappe.get_doc({"doctype": "CRM Deal Status", **cfg}).insert(ignore_permissions=True)

	for legacy_status in LEGACY_DEFAULT_DEAL_STATUSES:
		if frappe.db.exists("CRM Deal Status", legacy_status) and not frappe.db.exists(
			"CRM Deal", {"status": legacy_status}
		):
			frappe.delete_doc("CRM Deal Status", legacy_status, ignore_permissions=True)


def configure_custom_fields():
	"""Create minimal demo custom fields on CRM Lead, CRM Deal, and Contact."""
	create_custom_fields(CUSTOM_FIELDS, update=True)
	for doctype in CUSTOM_FIELDS:
		frappe.clear_cache(doctype=doctype)


def configure_fields_layout():
	"""Append custom fields to CRM Fields Layout side panels and data fields so they show in CRM UI."""
	for doctype, extra_fields in LAYOUT_FIELDS_BY_DOCTYPE.items():
		for layout_type in ("Side Panel", "Data Fields"):
			layout_name = f"{doctype}-{layout_type}"
			if not frappe.db.exists("CRM Fields Layout", layout_name):
				continue
			doc = frappe.get_doc("CRM Fields Layout", layout_name)
			if not doc.layout:
				continue
			layout_data = json.loads(doc.layout)
			updated = _append_fields_to_layout(layout_data, extra_fields)
			if updated:
				doc.layout = json.dumps(layout_data)
				doc.save(ignore_permissions=True)


def _append_fields_to_layout(layout_data, extra_fields):
	"""Idempotently add missing fields to the first column of the first section in a CRM layout."""
	existing = _collect_layout_fields(layout_data)
	missing = [f for f in extra_fields if f not in existing]
	if not missing or not isinstance(layout_data, list) or not layout_data:
		return False

	target_columns = None
	first_block = layout_data[0]
	if isinstance(first_block, dict):
		if "sections" in first_block and first_block["sections"]:
			target_columns = first_block["sections"][0].get("columns")
		elif "columns" in first_block:
			target_columns = first_block.get("columns")

	if not target_columns:
		return False

	target_fields = target_columns[0].setdefault("fields", [])
	target_fields.extend(missing)
	return True


def _collect_layout_fields(node):
	fields = set()
	if isinstance(node, list):
		for item in node:
			fields.update(_collect_layout_fields(item))
	elif isinstance(node, dict):
		for field in node.get("fields", []):
			if isinstance(field, str):
				fields.add(field)
		for key in ("sections", "columns"):
			if key in node:
				fields.update(_collect_layout_fields(node[key]))
	return fields


def configure_saved_views():
	"""Create or update the 6 public, pinned CRM View Settings views."""
	from frappe.model.document import get_controller

	for view in SAVED_VIEWS:
		existing_name = frappe.db.exists(
			"CRM View Settings",
			{"label": view["label"], "dt": view["dt"], "public": 1},
		)

		controller = get_controller(view["dt"])
		default_data = controller.default_list_data() if hasattr(controller, "default_list_data") else {}
		columns = default_data.get("columns", [])
		rows = list(default_data.get("rows", ["name"]))
		for extra_row in ("source", "lead_owner", "custom_next_follow_up_date", "expected_closure_date"):
			if frappe.get_meta(view["dt"]).has_field(extra_row) and extra_row not in rows:
				rows.append(extra_row)

		if existing_name:
			doc = frappe.get_doc("CRM View Settings", existing_name)
		else:
			doc = frappe.new_doc("CRM View Settings")

		doc.label = view["label"]
		doc.dt = view["dt"]
		doc.route_name = view["route_name"]
		doc.type = view["type"]
		doc.icon = view.get("icon")
		doc.user = ""
		doc.public = 1
		doc.pinned = 1
		doc.load_default_columns = 1
		doc.filters = json.dumps(view["filters"])
		doc.order_by = view["order_by"]
		doc.columns = json.dumps(columns)
		doc.rows = json.dumps(rows)
		if existing_name:
			doc.save(ignore_permissions=True)
		else:
			doc.insert(ignore_permissions=True)
