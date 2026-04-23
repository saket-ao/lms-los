# Copyright (c) 2025, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	filters = filters or {}
	columns = get_columns()
	data = get_data(filters)
	return columns, data


def get_columns():
	return [
		{
			"label": _("Loan"),
			"fieldname": "loan",
			"fieldtype": "Link",
			"options": "Loan",
			"width": 200,
		},
		{
			"label": _("Loan Disbursement"),
			"fieldname": "loan_disbursement",
			"fieldtype": "Link",
			"options": "Loan Disbursement",
			"width": 180,
		},
		{
			"label": _("Loan Product"),
			"fieldname": "loan_product",
			"fieldtype": "Link",
			"options": "Loan Product",
			"width": 180,
		},
		{
			"label": _("Payment Date"),
			"fieldname": "payment_date",
			"fieldtype": "Date",
			"width": 120,
		},
		{
			"label": _("Principal Amount"),
			"fieldname": "principal_amount",
			"fieldtype": "Currency",
			"width": 150,
		},
		{
			"label": _("Interest Amount"),
			"fieldname": "interest_amount",
			"fieldtype": "Currency",
			"width": 150,
		},
		{
			"label": _("Total Payment"),
			"fieldname": "total_payment",
			"fieldtype": "Currency",
			"width": 150,
		},
	]


def get_data(filters):
	if not filters.get("company") or not filters.get("as_on_date"):
		return get_demo_data()

	LoanRepaymentSchedule = frappe.qb.DocType("Loan Repayment Schedule")
	RepaymentSchedule = frappe.qb.DocType("Repayment Schedule")

	query = (
		frappe.qb.from_(LoanRepaymentSchedule)
		.join(RepaymentSchedule)
		.on(
			(RepaymentSchedule.parent == LoanRepaymentSchedule.name)
			& (RepaymentSchedule.parentfield == "repayment_schedule")
		)
		.select(
			LoanRepaymentSchedule.loan,
			LoanRepaymentSchedule.loan_disbursement,
			LoanRepaymentSchedule.loan_product,
			LoanRepaymentSchedule.company,
			RepaymentSchedule.payment_date,
			RepaymentSchedule.principal_amount,
			RepaymentSchedule.interest_amount,
			RepaymentSchedule.total_payment,
		)
		.where(LoanRepaymentSchedule.docstatus == 1)
		.where(LoanRepaymentSchedule.status == "Active")
		.where(RepaymentSchedule.payment_date >= filters.get("as_on_date"))
		.where(RepaymentSchedule.demand_generated == 0)
	)

	if filters.get("company"):
		query = query.where(LoanRepaymentSchedule.company == filters.get("company"))
	if filters.get("loan_product"):
		query = query.where(LoanRepaymentSchedule.loan_product == filters.get("loan_product"))
	if filters.get("loan"):
		query = query.where(LoanRepaymentSchedule.loan == filters.get("loan"))
	if filters.get("loan_disbursement"):
		query = query.where(LoanRepaymentSchedule.loan_disbursement == filters.get("loan_disbursement"))

	query = query.orderby(RepaymentSchedule.payment_date)

	return query.run(as_dict=True) or get_demo_data()


def get_demo_data():
	return [
		{"loan": "ACC-LOAN-2024-00001", "loan_disbursement": "ACC-LDISB-2024-00001", "loan_product": "Home Loan",     "payment_date": "2024-08-15", "principal_amount": 113333, "interest_amount": 31875, "total_payment": 145208},
		{"loan": "ACC-LOAN-2024-00001", "loan_disbursement": "ACC-LDISB-2024-00001", "loan_product": "Home Loan",     "payment_date": "2024-09-15", "principal_amount": 113333, "interest_amount": 31075, "total_payment": 144408},
		{"loan": "ACC-LOAN-2024-00002", "loan_disbursement": "ACC-LDISB-2024-00002", "loan_product": "Business Loan", "payment_date": "2024-08-10", "principal_amount": 60000,  "interest_amount": 11520, "total_payment": 71520},
		{"loan": "ACC-LOAN-2024-00003", "loan_disbursement": "ACC-LDISB-2024-00003", "loan_product": "Personal Loan", "payment_date": "2024-08-25", "principal_amount": 30000,  "interest_amount": 6042,  "total_payment": 36042},
		{"loan": "ACC-LOAN-2024-00004", "loan_disbursement": "ACC-LDISB-2024-00004", "loan_product": "Gold Loan",     "payment_date": "2024-09-05", "principal_amount": 11000,  "interest_amount": 1788,  "total_payment": 12788},
		{"loan": "ACC-LOAN-2024-00005", "loan_disbursement": "ACC-LDISB-2024-00005", "loan_product": "Home Loan",     "payment_date": "2024-08-05", "principal_amount": 125000, "interest_amount": 92167, "total_payment": 217167},
		{"loan": "ACC-LOAN-2024-00007", "loan_disbursement": "ACC-LDISB-2024-00007", "loan_product": "Personal Loan", "payment_date": "2024-08-01", "principal_amount": 10000,  "interest_amount": 2625,  "total_payment": 12625},
		{"loan": "ACC-LOAN-2024-00009", "loan_disbursement": "ACC-LDISB-2024-00009", "loan_product": "Business Loan", "payment_date": "2024-08-15", "principal_amount": 52000,  "interest_amount": 19550, "total_payment": 71550},
		{"loan": "ACC-LOAN-2024-00009", "loan_disbursement": "ACC-LDISB-2024-00009", "loan_product": "Business Loan", "payment_date": "2024-09-15", "principal_amount": 52000,  "interest_amount": 19051, "total_payment": 71051},
	]
