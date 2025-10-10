import frappe
from profornitura_erpnext.dashboard.bid_manager import get_data

def get_context(context):
    if frappe.session.user == "Guest":
        frappe.throw("Access denied", frappe.PermissionError)
    context.tenders = get_data()
    context.no_cache = 1
    context.title = "Bid Manager Dashboard – Timeline AI"
