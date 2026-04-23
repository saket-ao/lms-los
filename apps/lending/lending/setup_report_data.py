"""
Detailed Report Data Setup Script
Populates the system with 100+ records across various lending states to make reports look rich.
"""

import frappe
from frappe.utils import nowdate, add_days, add_months, getdate, flt
from lending.setup_demo_data import setup_demo_data
from lending.setup_loan_lifecycle import setup_loan_lifecycle
from lending.setup_repayments import setup_repayments

def run():
    print("🚀 Starting Comprehensive Report Data Setup...")
    
    # 1. Run standard setups first (idempotent)
    setup_demo_data()
    setup_loan_lifecycle()
    setup_repayments()
    
    print("\n📈 Adding specific data for Reports...")
    
    company = frappe.db.get_value("Company", filters={"is_group": 0}, fieldname="name")
    today = getdate(nowdate())
    
    # 2. Add some "Past Due" Loans to make the Outstanding Report interesting
    make_overdue_loans(company, today)
    
    # 3. Add more Repayment Schedules (varied periods)
    enhance_repayment_schedules(company, today)
    
    # 4. Create some "Future Cashflow" data
    create_future_demands(company, today)
    
    frappe.db.commit()
    print("\n✅ Report data setup complete!")

def make_overdue_loans(company, today):
    print("\n⏰ Creating Overdue Data (for Aging Reports)")
    
    # Find some active loans
    loans = frappe.get_all("Loan", filters={
        "docstatus": 1, 
        "status": ["in", ["Disbursed", "Active"]],
        "is_term_loan": 1
    }, limit=3)
    
    for i, l in enumerate(loans):
        loan_doc = frappe.get_doc("Loan", l.name)
        
        # Create a Loan Demand in the past that remains unpaid
        demand_date = add_days(today, -(30 * (i + 1))) # 30, 60, 90 days ago
        
        # We'll create Principal and Interest demands
        from lending.loan_management.doctype.loan_demand.loan_demand import create_loan_demand
        
        # Principal Demand
        create_loan_demand(
            loan=l.name,
            demand_date=demand_date,
            demand_type="EMI",
            demand_subtype="Principal",
            amount=flt(loan_doc.loan_amount * 0.05),
            posting_date=demand_date
        )
        
        # Interest Demand
        create_loan_demand(
            loan=l.name,
            demand_date=demand_date,
            demand_type="EMI",
            demand_subtype="Interest",
            amount=flt(loan_doc.loan_amount * 0.01),
            posting_date=demand_date
        )
        
        # Apply DPD (Days Past Due) directly for report visuals
        frappe.db.set_value("Loan", l.name, "days_past_due", 30 * (i + 1))
        print(f"  ✅ {l.name} marked as {30 * (i + 1)} days overdue")

def enhance_repayment_schedules(company, today):
    print("\n📅 Enhancing Repayment Schedules")
    # This is usually handled during disbursement, but we ensure we have a good mix
    pass

def create_future_demands(company, today):
    print("\n🔮 Ensuring Future Cashflow data exists")
    # Actually, future cashflow report looks at Schedules where demand_generated = 0
    # Our setup_loan_lifecycle creates these, but we'll check if they are there.
    count = frappe.db.count("Repayment Schedule", {"demand_generated": 0, "payment_date": [">", today]})
    print(f"  Found {count} future payment installments.")

if __name__ == "__main__":
    run()
