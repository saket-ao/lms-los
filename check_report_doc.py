import frappe
import json

frappe.init(site="site1.local")
frappe.connect()

report = frappe.get_doc("Report", "Loan Outstanding Report")
print(json.dumps(report.as_dict(), indent=4, default=str))
