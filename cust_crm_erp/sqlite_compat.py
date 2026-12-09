import frappe
from pypika.functions import Coalesce, Function

_PATCHED = False


def _sqlite_idle_since(table):
	"""SQLite equivalent of MariaDB GREATEST(...) using multi-arg scalar MAX(...)."""
	return Function(
		"MAX",
		table.modified,
		Coalesce(table.last_inbound_at, table.modified),
		Coalesce(table.last_outbound_at, table.modified),
	)


class _SQLiteTimestampDiff(Function):
	"""SQLite equivalent of MariaDB TIMESTAMPDIFF(DAY, start, end) using Frappe's registered datediff."""

	def __init__(self, unit, start, end, **kwargs):
		super().__init__("datediff", end, start, **kwargs)


def apply_sqlite_compat():
	"""Patch MariaDB-only SQL functions in Frappe CRM Home & Dashboard when running on SQLite."""
	global _PATCHED
	if _PATCHED:
		return

	if getattr(frappe.db, "db_type", None) != "sqlite":
		return

	import crm.api.dashboard as dashboard
	import crm.fcrm.doctype.crm_dashboard.brief as brief
	import crm.fcrm.doctype.crm_dashboard.home_widgets as home_widgets

	home_widgets.idle_since = _sqlite_idle_since
	brief.idle_since = _sqlite_idle_since
	dashboard.TimestampDiff = _SQLiteTimestampDiff
	_PATCHED = True
