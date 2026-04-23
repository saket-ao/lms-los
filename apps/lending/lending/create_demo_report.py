import frappe
import os

def run():
    report_name = "Demo Report"
    if not frappe.db.exists("Report", report_name):
        doc = frappe.get_doc({
            "doctype": "Report",
            "name": report_name,
            "report_name": report_name,
            "report_type": "Script Report",
            "is_standard": "Yes",
            "module": "Loan Management",
            "ref_doctype": "Loan"
        })
        doc.insert()
        print(f"Report {report_name} created.")
    else:
        print(f"Report {report_name} already exists.")
    
    # Create the boilerplate files
    repo_path = frappe.get_app_path("lending", "loan_management", "report", "demo_report")
    os.makedirs(repo_path, exist_ok=True)
    
    py_path = os.path.join(repo_path, "demo_report.py")
    js_path = os.path.join(repo_path, "demo_report.js")
    
    with open(py_path, "w") as f:
        f.write('''import frappe

def execute(filters=None):
    columns = [{"label": "Name", "fieldname": "name", "fieldtype": "Data", "width": 100}]
    data = [{"name": "Demo row"}]
    return columns, data''')
        
    with open(js_path, "w") as f:
        f.write('''frappe.query_reports["Demo Report"] = {
    filters: []
};''')
    
    print(f"Files created at {repo_path}")

if __name__ == "__main__":
    run()
