import frappe
import json

def run():
    report_name = "Loan Outstanding Report"
    doc = frappe.get_doc("Report", report_name)
    
    print(f"--- Report: {report_name} ---")
    print(f"Disabled: {doc.disabled}")
    print(f"Is Standard: {doc.is_standard}")
    print(f"Report Type: {doc.report_type}")
    print(f"Module: {doc.module}")
    
    # Check if the JS file exists where Frappe expects it
    import os
    app_path = frappe.get_app_path("lending")
    js_path = os.path.join(app_path, "loan_management", "report", "loan_outstanding_report", "loan_outstanding_report.js")
    print(f"JS File Path: {js_path}")
    print(f"JS File Exists: {os.path.exists(js_path)}")
    
    # Check roles
    roles = [d.role for d in doc.roles]
    print(f"Allowed Roles: {roles}")

if __name__ == "__main__":
    run()
