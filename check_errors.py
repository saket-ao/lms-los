import frappe
import json

frappe.init(site="site1.local")
frappe.connect()

errors = frappe.get_all("Error Log", fields=["method", "error", "creation"], limit=5, order_by="creation desc")
print(json.dumps(errors, indent=4))
