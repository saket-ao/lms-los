import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns()
	data = get_demo_data()
	chart = get_chart(data)
	return columns, data, None, chart


def get_columns():
	return [
		{"label": _("Loan"), "fieldname": "loan", "fieldtype": "Data", "width": 180},
		{"label": _("Applicant"), "fieldname": "applicant", "fieldtype": "Data", "width": 160},
		{"label": _("Loan Product"), "fieldname": "loan_product", "fieldtype": "Data", "width": 150},
		{"label": _("Disbursed Amount"), "fieldname": "disbursed_amount", "fieldtype": "Currency", "width": 150},
		{"label": _("Outstanding"), "fieldname": "outstanding", "fieldtype": "Currency", "width": 150},
		{"label": _("EMIs Paid"), "fieldname": "emis_paid", "fieldtype": "Int", "width": 100},
		{"label": _("Tenure (Months)"), "fieldname": "tenure", "fieldtype": "Int", "width": 130},
		{"label": _("Rate (%)"), "fieldname": "rate", "fieldtype": "Percent", "width": 100},
		{"label": _("Days Past Due"), "fieldname": "days_past_due", "fieldtype": "Int", "width": 120},
		{"label": _("Status"), "fieldname": "status", "fieldtype": "Data", "width": 100},
	]


def get_demo_data():
	return [
		{"loan": "ACC-LOAN-2024-00001", "applicant": "Rajesh Kumar",    "loan_product": "Home Loan",     "disbursed_amount": 4500000, "outstanding": 3820000, "emis_paid": 6,  "tenure": 240, "rate": 8.5,  "days_past_due": 0,  "status": "Active"},
		{"loan": "ACC-LOAN-2024-00002", "applicant": "Priya Sharma",    "loan_product": "Business Loan", "disbursed_amount": 1200000, "outstanding":  960000, "emis_paid": 4,  "tenure": 60,  "rate": 12.0, "days_past_due": 0,  "status": "Active"},
		{"loan": "ACC-LOAN-2024-00003", "applicant": "Amit Singh",      "loan_product": "Personal Loan", "disbursed_amount":  500000, "outstanding":  410000, "emis_paid": 3,  "tenure": 36,  "rate": 14.5, "days_past_due": 15, "status": "Active"},
		{"loan": "ACC-LOAN-2024-00004", "applicant": "Sunita Verma",    "loan_product": "Gold Loan",     "disbursed_amount":  250000, "outstanding":  195000, "emis_paid": 5,  "tenure": 24,  "rate": 11.0, "days_past_due": 0,  "status": "Active"},
		{"loan": "ACC-LOAN-2024-00005", "applicant": "Vikram Patel",    "loan_product": "Home Loan",     "disbursed_amount": 3200000, "outstanding": 2950000, "emis_paid": 2,  "tenure": 180, "rate": 8.75, "days_past_due": 0,  "status": "Active"},
		{"loan": "ACC-LOAN-2024-00006", "applicant": "Kavitha Nair",    "loan_product": "Business Loan", "disbursed_amount":  800000, "outstanding":  560000, "emis_paid": 8,  "tenure": 48,  "rate": 13.0, "days_past_due": 32, "status": "Active"},
		{"loan": "ACC-LOAN-2024-00007", "applicant": "Suresh Iyer",     "loan_product": "Personal Loan", "disbursed_amount":  300000, "outstanding":  210000, "emis_paid": 9,  "tenure": 24,  "rate": 15.0, "days_past_due": 0,  "status": "Active"},
		{"loan": "ACC-LOAN-2024-00008", "applicant": "Meena Joshi",     "loan_product": "Home Loan",     "disbursed_amount": 5500000, "outstanding": 5500000, "emis_paid": 0,  "tenure": 300, "rate": 8.25, "days_past_due": 0,  "status": "Disbursed"},
		{"loan": "ACC-LOAN-2024-00009", "applicant": "Ramesh Agarwal",  "loan_product": "Gold Loan",     "disbursed_amount":  175000, "outstanding":       0, "emis_paid": 12, "tenure": 12,  "rate": 10.5, "days_past_due": 0,  "status": "Closed"},
		{"loan": "ACC-LOAN-2024-00010", "applicant": "Deepa Krishnan",  "loan_product": "Business Loan", "disbursed_amount": 2000000, "outstanding": 1740000, "emis_paid": 5,  "tenure": 84,  "rate": 11.5, "days_past_due": 60, "status": "Active"},
	]


def get_chart(data):
	active = [r for r in data if r["status"] == "Active"]
	labels = [r["applicant"] for r in active[:6]]
	values = [r["outstanding"] for r in active[:6]]
	return {
		"data": {"labels": labels, "datasets": [{"name": _("Outstanding"), "values": values}]},
		"type": "bar",
		"colors": ["#1D4ED8"],
	}
