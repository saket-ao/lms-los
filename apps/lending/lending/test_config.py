import frappe

def run():
    print(f"Loan Management App: {frappe.db.get_value('Module Def', 'Loan Management', 'app_name')}")
    print(f"Report App: {frappe.db.get_value('Report', 'Loan Outstanding Report', 'module')}")
    print(f"Is Standard: {frappe.db.get_value('Report', 'Loan Outstanding Report', 'is_standard')}")
