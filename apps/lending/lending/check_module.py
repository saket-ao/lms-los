import frappe

def run():
    module = frappe.get_doc("Module Def", "Loan Management")
    print(f"Module: {module.name}")
    print(f"App: {module.app_name}")
    
    report = frappe.get_doc("Report", "Loan Outstanding Report")
    print(f"Report: {report.name}")
    print(f"Module: {report.module}")
    print(f"App Context (via python): {frappe.local.module_app.get('loan_management')}")

if __name__ == "__main__":
    run()
