import frappe

def check_reports():
    reports = [
        "Loan Outstanding Report",
        "Past Cashflow Report",
        "Future Cashflow Report",
        "Loan Repayment and Closure",
        "Loan Security Status",
        "Loan Security Exposure",
        "Applicant-Wise Loan Security Exposure"
    ]
    
    for report_name in reports:
        doc = frappe.db.get_value("Report", report_name, ["name", "is_standard", "disabled", "report_type", "module"], as_dict=True)
        if doc:
            print(f"Report: {report_name}")
            print(f"  Standard: {doc.is_standard}")
            print(f"  Disabled: {doc.disabled}")
            print(f"  Type: {doc.report_type}")
            print(f"  Module: {doc.module}")
        else:
            print(f"Report: {report_name} NOT FOUND in database")
        print("-" * 20)

if __name__ == "__main__":
    frappe.init(site="site1.local")
    frappe.connect()
    check_reports()
    frappe.destroy()
