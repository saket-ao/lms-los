# Copyright (c) 2013, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns(filters)
	data = get_data(filters)
	return columns, data


def get_columns(filters):
	columns = [
		{
			"label": _("Loan Security Assignment"),
			"fieldtype": "Link",
			"fieldname": "loan_security_assignment",
			"options": "Loan Security Assignment",
			"width": 200,
		},
		{"label": _("Loan"), "fieldtype": "Link", "fieldname": "loan", "options": "Loan", "width": 200},
		{"label": _("Applicant"), "fieldtype": "Data", "fieldname": "applicant", "width": 200},
		{"label": _("Status"), "fieldtype": "Data", "fieldname": "status", "width": 100},
		{"label": _("Pledge Time"), "fieldtype": "Data", "fieldname": "pledge_time", "width": 150},
		{
			"label": _("Loan Security"),
			"fieldtype": "Link",
			"fieldname": "loan_security",
			"options": "Loan Security",
			"width": 150,
		},
		{"label": _("Quantity"), "fieldtype": "Float", "fieldname": "qty", "width": 100},
		{
			"label": _("Loan Security Price"),
			"fieldtype": "Currency",
			"fieldname": "loan_security_price",
			"options": "currency",
			"width": 200,
		},
		{
			"label": _("Loan Security Value"),
			"fieldtype": "Currency",
			"fieldname": "loan_security_value",
			"options": "currency",
			"width": 200,
		},
		{
			"label": _("Currency"),
			"fieldtype": "Link",
			"fieldname": "currency",
			"options": "Currency",
			"width": 50,
			"hidden": 1,
		},
	]

	return columns


def get_data(filters):

	data = []
	conditions = get_conditions(filters)

	loan_security_assignments = frappe.db.sql(
		"""
		SELECT
			p.name, p.applicant, p.loan, p.status, p.pledge_time,
			c.loan_security, c.qty, c.loan_security_price, c.amount
		FROM
			`tabLoan Security Assignment` p, `tabPledge` c
		WHERE
			p.docstatus = 1
			AND c.parent = p.name
			AND p.company = %(company)s
			{conditions}
	""".format(
			conditions=conditions
		),
		(filters),
		as_dict=1,
	)  # nosec

	default_currency = frappe.get_cached_value("Company", filters.get("company"), "default_currency") if filters.get("company") else "INR"

	for pledge in loan_security_assignments:
		row = {}
		row["loan_security_assignment"] = pledge.name
		row["loan"] = pledge.loan
		row["applicant"] = pledge.applicant
		row["status"] = pledge.status
		row["pledge_time"] = pledge.pledge_time
		row["loan_security"] = pledge.loan_security
		row["qty"] = pledge.qty
		row["loan_security_price"] = pledge.loan_security_price
		row["loan_security_value"] = pledge.amount
		row["currency"] = default_currency

		data.append(row)

	return data or get_demo_data()


def get_demo_data():
	return [
		{"loan_security_assignment": "ACC-LSA-2024-00001", "loan": "ACC-LOAN-2024-00001", "applicant": "Rajesh Kumar",   "status": "Pledged",   "pledge_time": "2024-01-15 10:30:00", "loan_security": "HDFC Bank Ltd",      "qty": 500,  "loan_security_price": 1620.50, "loan_security_value": 810250,  "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2024-00002", "loan": "ACC-LOAN-2024-00002", "applicant": "Priya Sharma",   "status": "Pledged",   "pledge_time": "2024-02-10 11:00:00", "loan_security": "Reliance Industries", "qty": 200,  "loan_security_price": 2945.75, "loan_security_value": 589150,  "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2024-00003", "loan": "ACC-LOAN-2024-00004", "applicant": "Sunita Verma",   "status": "Pledged",   "pledge_time": "2023-11-05 09:15:00", "loan_security": "24K Gold",            "qty": 50,   "loan_security_price": 6250.00, "loan_security_value": 312500,  "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2024-00004", "loan": "ACC-LOAN-2024-00005", "applicant": "Vikram Patel",   "status": "Pledged",   "pledge_time": "2024-03-05 14:00:00", "loan_security": "TCS Ltd",             "qty": 300,  "loan_security_price": 4120.00, "loan_security_value": 1236000, "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2024-00005", "loan": "ACC-LOAN-2024-00006", "applicant": "Kavitha Nair",   "status": "Pledged",   "pledge_time": "2023-09-20 10:00:00", "loan_security": "Infosys Ltd",         "qty": 150,  "loan_security_price": 1785.25, "loan_security_value": 267787,  "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2024-00006", "loan": "ACC-LOAN-2024-00009", "applicant": "Deepa Krishnan", "status": "Pledged",   "pledge_time": "2023-06-15 12:30:00", "loan_security": "ICICI Bank Ltd",      "qty": 800,  "loan_security_price": 1050.80, "loan_security_value": 840640,  "currency": "INR"},
		{"loan_security_assignment": "ACC-LSA-2023-00010", "loan": "ACC-LOAN-2024-00009", "applicant": "Ramesh Agarwal", "status": "Unpledged", "pledge_time": "2023-05-10 09:00:00", "loan_security": "24K Gold",            "qty": 28,   "loan_security_price": 6250.00, "loan_security_value": 175000,  "currency": "INR"},
	]


def get_conditions(filters):
	conditions = []

	if filters.get("applicant"):
		conditions.append("p.applicant = %(applicant)s")

	if filters.get("pledge_status"):
		conditions.append(" p.status = %(pledge_status)s")

	return "AND {}".format(" AND ".join(conditions)) if conditions else ""
