from unittest.mock import MagicMock, patch

import frappe
from frappe.tests import IntegrationTestCase


class TestCustCrmErp(IntegrationTestCase):
	def test_crm_configuration_applied(self):
		from cust_crm_erp.crm_setup.config import (
			DEAL_STATUSES,
			LEAD_SOURCES,
			SAVED_VIEWS,
			setup_crm_configuration,
		)

		setup_crm_configuration()

		for source in LEAD_SOURCES:
			self.assertTrue(frappe.db.exists("CRM Lead Source", source))

		for status in DEAL_STATUSES:
			self.assertTrue(frappe.db.exists("CRM Deal Status", status["deal_status"]))

		lead_meta = frappe.get_meta("CRM Lead")
		for fieldname in (
			"custom_lead_title",
			"custom_product_interest",
			"custom_expected_order_value",
			"custom_expected_close_date",
			"custom_next_follow_up_date",
			"custom_customer_type",
			"custom_whatsapp_opt_in_status",
		):
			self.assertTrue(lead_meta.has_field(fieldname), f"Missing {fieldname} on CRM Lead")

		deal_meta = frappe.get_meta("CRM Deal")
		for fieldname in (
			"custom_deal_title",
			"custom_product_interest",
			"custom_expected_order_value",
			"custom_next_follow_up_date",
			"custom_customer_type",
			"custom_whatsapp_opt_in_status",
		):
			self.assertTrue(deal_meta.has_field(fieldname), f"Missing {fieldname} on CRM Deal")

		for view in SAVED_VIEWS:
			self.assertTrue(
				frappe.db.exists("CRM View Settings", {"label": view["label"], "dt": view["dt"], "public": 1})
			)

		if "frappe_whatsapp" in frappe.get_installed_apps():
			from crm.api.whatsapp import is_whatsapp_enabled

			self.assertTrue(is_whatsapp_enabled())

	def test_demo_seed_is_idempotent(self):
		from cust_crm_erp.demo.seed import DEMO_CONTACTS, DEMO_LEADS, setup_demo_data

		first = setup_demo_data(commit=False)
		second = setup_demo_data(commit=False)

		self.assertEqual(len(first["contacts"]), len(DEMO_CONTACTS))
		self.assertEqual(len(first["leads"]), len(DEMO_LEADS))
		self.assertEqual(first["leads"], second["leads"])
		self.assertEqual(first["deals"], second["deals"])

	def test_whatsapp_auto_lead_creation_for_unknown_number(self):
		from cust_crm_erp.whatsapp.handlers import auto_create_lead_from_whatsapp

		msg = MagicMock()
		msg.name = "WA-MSG-TEST-001"
		msg.owner = "Administrator"
		msg.type = "Incoming"
		msg.message = "Hi, can you share prices for cotton nightwear?"
		msg.get.side_effect = lambda key, default=None: {
			"from": "+919000099999",
			"profile_name": "Kiran Test",
			"message": "Hi, can you share prices for cotton nightwear?",
			"reference_doctype": None,
			"reference_name": None,
		}.get(key, default)

		with (
			patch("cust_crm_erp.whatsapp.handlers._find_existing_record", return_value=None),
			patch("frappe.enqueue"),
			patch("frappe.publish_realtime"),
			patch("frappe.utils.global_search.update_global_search"),
		):
			lead_name = auto_create_lead_from_whatsapp(msg)

		self.assertIsNotNone(lead_name)
		try:
			lead = frappe.get_doc("CRM Lead", lead_name)
			self.assertEqual(lead.source, "WhatsApp")
			self.assertEqual(lead.mobile_no, "+919000099999")
			msg.db_set.assert_called_once_with(
				{"reference_doctype": "CRM Lead", "reference_name": lead_name},
				update_modified=False,
			)
		finally:
			frappe.delete_doc("CRM Lead", lead_name, ignore_permissions=True, force=True)

	def test_home_and_dashboard_queries_work(self):
		from crm.api.dashboard import get_dashboard
		from crm.api.home import get_brief, get_widget_data

		from cust_crm_erp.sqlite_compat import apply_sqlite_compat

		apply_sqlite_compat()

		brief = get_brief("team")
		self.assertIn("items", brief)

		team = get_widget_data("team_overview", "Both")
		self.assertIn("rows", team)

		dashboard = get_dashboard()
		self.assertGreater(len(dashboard), 0)
