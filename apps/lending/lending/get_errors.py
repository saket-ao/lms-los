import frappe
import json

def run():
    errors = frappe.get_all("Error Log", 
        fields=["name", "method", "error", "creation"], 
        limit=5, 
        order_by="creation desc")
    
    for err in errors:
        print(f"--- Error Log: {err.name} ({err.creation}) ---")
        print(f"Method: {err.method}")
        print(f"Error:\n{err.error}")
        print("-" * 40)

if __name__ == "__main__":
    run()
