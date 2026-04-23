import frappe
from frappe.desk.query_report import get_script

def run():
    script_data = get_script("Loan Outstanding Report")
    print(f"Script Length: {len(script_data.get('script', ''))}")
    print(f"HTML Format Length: {len(script_data.get('html_format', ''))}")
    print(f"Filters Count: {len(script_data.get('filters', []))}")
    
    if script_data.get('script'):
        print("First 100 chars of script:")
        print(script_data['script'][:100])

if __name__ == "__main__":
    run()
