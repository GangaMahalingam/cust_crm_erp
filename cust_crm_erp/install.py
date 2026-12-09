from cust_crm_erp.crm_setup.config import setup_crm_configuration
from cust_crm_erp.demo.seed import seed_whatsapp_messages, setup_demo_data
from cust_crm_erp.whatsapp.templates import seed_whatsapp_templates


def after_install():
	"""Configure Hazel CRM demo defaults, custom fields, views, and seed data."""
	setup_demo_data()


def after_migrate():
	"""Keep CRM configuration, custom fields, layouts, and saved views synced across migrations."""
	setup_crm_configuration()
	seed_whatsapp_templates()


def after_app_install(app_name):
	"""Seed WhatsApp message templates and sample messages if frappe_whatsapp is installed later."""
	if app_name == "frappe_whatsapp":
		seed_whatsapp_templates()
		seed_whatsapp_messages()
