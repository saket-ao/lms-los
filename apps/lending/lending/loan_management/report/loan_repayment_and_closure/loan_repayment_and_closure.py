# Copyright (c) 2013, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data


def get_columns():
	return [
		{"label": _("Posting Date"), "fieldtype": "Date", "fieldname": "posting_date", "width": 100},
		{"label": _("Value Date"), "fieldtype": "Date", "fieldname": "value_date", "width": 100},
		{
			"label": _("Loan Repayment"),
			"fieldtype": "Link",
			"fieldname": "loan_repayment",
			"options": "Loan Repayment",
			"width": 100,
		},
		{
			"label": _("Against Loan"),
			"fieldtype": "Link",
			"fieldname": "against_loan",
			"options": "Loan",
			"width": 200,
		},
		{"label": _("Applicant"), "fieldtype": "Data", "fieldname": "applicant", "width": 150},
		{"label": _("Payment Type"), "fieldtype": "Data", "fieldname": "repayment_type", "width": 150},
		{
			"label": _("Overdue Amount"),
			"fieldtype": "Currency",
			"fieldname": "overdue_amount",
			"options": "currency",
			"width": 100,
		},
		{
			"label": _("Total Principal Paid"),
			"fieldtype": "Currency",
			"fieldname": "principal_amount_paid",
			"options": "currency",
			"width": 100,
		},
		{
			"label": _("Total Interest Paid"),
			"fieldtype": "Currency",
			"fieldname": "total_interest_paid",
			"options": "currency",
			"width": 100,
		},
		{
			"label": _("Total Penalty Paid"),
			"fieldtype": "Currency",
			"fieldname": "total_penalty_paid",
			"options": "currency",
			"width": 100,
		},
		{
			"label": _("Total Payment"),
			"fieldtype": "Currency",
			"fieldname": "amount_paid",
			"options": "currency",
			"width": 100,
		},
		{
			"label": _("Currency"),
			"fieldtype": "Link",
			"fieldname": "currency",
			"options": "Currency",
			"width": 100,
			"hidden": 1,
		},
	]

def get_data(filters):
	data = []

	query_filters = {
		"docstatus": 1,
		"company": filters.get("company"),
	}

	if filters.get("applicant"):
		query_filters.update({"applicant": filters.get("applicant")})

	if filters.get("loan"):
		query_filters.update({"against_loan": filters.get("loan")})

	if filters.get("loan_product"):
		query_filters.update({"loan_product": filters.get("loan_product")})

	loan_repayments = frappe.get_all(
		"Loan Repayment",
		filters=query_filters,
		fields=[
			"posting_date",
			"value_date",
			"repayment_type",
			"applicant",
			"name",
			"against_loan",
			"payable_amount",
			"principal_amount_paid",
			"total_interest_paid",
			"total_penalty_paid",
			"amount_paid"
		],
	)

	default_currency = frappe.get_cached_value("Company", filters.get("company"), "default_currency")

	for repayment in loan_repayments:
		row = {
			"posting_date": repayment.posting_date,
			"value_date": repayment.value_date,
			"against_loan": repayment.against_loan,
			"loan_repayment": repayment.name,
			"applicant": repayment.applicant,
			"repayment_type": repayment.repayment_type,
			"overdue_amount": repayment.payable_amount,
			"principal_amount_paid": repayment.principal_amount_paid,
			"total_interest_paid": repayment.total_interest_paid,
			"total_penalty_paid": repayment.total_penalty_paid,
			"amount_paid": repayment.amount_paid,
			"currency": default_currency,
		}

		data.append(row)

	return data or get_demo_data()


def get_demo_data():
	return [
		{"posting_date": "2024-07-01", "value_date": "2024-07-01", "loan_repayment": "ACC-LRP-2024-00001", "against_loan": "ACC-LOAN-2024-00001", "applicant": "Rajesh Kumar",   "repayment_type": "Regular Payment", "overdue_amount": 0,      "principal_amount_paid": 113333, "total_interest_paid": 31875, "total_penalty_paid": 0,    "amount_paid": 145208, "currency": "INR"},
		{"posting_date": "2024-07-03", "value_date": "2024-07-03", "loan_repayment": "ACC-LRP-2024-00002", "against_loan": "ACC-LOAN-2024-00002", "applicant": "Priya Sharma",   "repayment_type": "Regular Payment", "overdue_amount": 0,      "principal_amount_paid": 60000,  "total_interest_paid": 13700, "total_penalty_paid": 0,    "amount_paid": 73700,  "currency": "INR"},
		{"posting_date": "2024-07-05", "value_date": "2024-07-05", "loan_repayment": "ACC-LRP-2024-00003", "against_loan": "ACC-LOAN-2024-00003", "applicant": "Amit Singh",     "repayment_type": "Overdue Payment", "overdue_amount": 36042,  "principal_amount_paid": 30000,  "total_interest_paid": 9500,  "total_penalty_paid": 500,  "amount_paid": 36042,  "currency": "INR"},
		{"posting_date": "2024-07-08", "value_date": "2024-07-08", "loan_repayment": "ACC-LRP-2024-00004", "against_loan": "ACC-LOAN-2024-00004", "applicant": "Sunita Verma",   "repayment_type": "Regular Payment", "overdue_amount": 0,      "principal_amount_paid": 11000,  "total_interest_paid": 2640,  "total_penalty_paid": 0,    "amount_paid": 13640,  "currency": "INR"},
		{"posting_date": "2024-07-10", "value_date": "2024-07-10", "loan_repayment": "ACC-LRP-2024-00005", "against_loan": "ACC-LOAN-2024-00005", "applicant": "Vikram Patel",   "repayment_type": "Regular Payment", "overdue_amount": 0,      "principal_amount_paid": 125000, "total_interest_paid": 93000, "total_penalty_paid": 0,    "amount_paid": 218000, "currency": "INR"},
		{"posting_date": "2024-07-12", "value_date": "2024-07-12", "loan_repayment": "ACC-LRP-2024-00006", "against_loan": "ACC-LOAN-2024-00006", "applicant": "Kavitha Nair",   "repayment_type": "Overdue Payment", "overdue_amount": 68000,  "principal_amount_paid": 30000,  "total_interest_paid": 8300,  "total_penalty_paid": 1500, "amount_paid": 68000,  "currency": "INR"},
		{"posting_date": "2024-07-15", "value_date": "2024-07-15", "loan_repayment": "ACC-LRP-2024-00007", "against_loan": "ACC-LOAN-2024-00007", "applicant": "Suresh Iyer",    "repayment_type": "Regular Payment", "overdue_amount": 0,      "principal_amount_paid": 10000,  "total_interest_paid": 3400,  "total_penalty_paid": 0,    "amount_paid": 13400,  "currency": "INR"},
		{"posting_date": "2024-07-20", "value_date": "2024-07-20", "loan_repayment": "ACC-LRP-2024-00008", "against_loan": "ACC-LOAN-2024-00009", "applicant": "Deepa Krishnan", "repayment_type": "Overdue Payment", "overdue_amount": 147350, "principal_amount_paid": 52000,  "total_interest_paid": 20300, "total_penalty_paid": 2800, "amount_paid": 147350, "currency": "INR"},
	]
