// Lending — form page colour tagging (doctype → accent colour on body)
// Card tagging removed: was causing visible re-render flash on workspace load.

const DOCTYPE_COLOURS = {
	"Loan Application":                "blue",
	"Loan":                            "blue",
	"Loan Product":                    "blue",
	"Loan Category":                   "blue",
	"Loan Restructure":                "blue",
	"Process Loan Interest Accrual":   "violet",
	"Process Loan Demand":             "violet",
	"Process Loan Security Shortfall": "violet",
	"Process Loan Classification":     "violet",
	"Loan Disbursement":               "emerald",
	"Loan Repayment":                  "emerald",
	"Loan Repayment Schedule":         "emerald",
	"Loan Interest Accrual":           "emerald",
	"Loan Demand":                     "emerald",
	"Loan Security Deposit":           "emerald",
	"Loan Security":                   "amber",
	"Loan Security Type":              "amber",
	"Loan Security Price":             "amber",
	"Loan Security Assignment":        "amber",
	"Loan Security Release":           "amber",
	"Loan Security Shortfall":         "amber",
	"Loan Classification":             "rose",
	"Loan NPA Log":                    "rose",
	"Days Past Due Log":               "rose",
	"Loan Transfer":                   "teal",
	"Branch":                          "teal",
	"Loan Adjustment":                 "indigo",
	"Loan Write Off":                  "indigo",
	"Loan Refund":                     "indigo",
	"Loan Balance Adjustment":         "indigo",
	"Loan Partner":                    "cyan",
	"Bank":                            "slate",
	"Bank Account":                    "slate",
	"Loan Origination Settings":       "purple",
	"Loan Document Type":              "purple",
};

function tagFormPage() {
	const route = frappe.get_route();
	if (!route || route.length < 2) return;
	const doctype = route[1];
	const colour = DOCTYPE_COLOURS[doctype];
	document.body.removeAttribute("data-ln-doctype");
	if (colour) document.body.setAttribute("data-ln-doctype", colour);
}

frappe.router.on("change", () => { setTimeout(tagFormPage, 150); });
frappe.ready(() => { setTimeout(tagFormPage, 150); });
