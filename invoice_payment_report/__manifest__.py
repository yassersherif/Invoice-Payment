# -*- coding: utf-8 -*-
{
    'name': 'Invoice Payment Report',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Third print option on invoices: full invoice details plus the registered payments.',
    'description': """
Invoice Payment Report
======================

Adds a third entry to the Print menu of customer invoices, vendor bills and
credit notes, next to "Invoice PDF" and "PDF without Payment":

    Invoice Payment

The report prints every invoice detail (company header, customer, invoice
dates and references, order lines with taxes, tax summary, totals, terms and
conditions, signatures) and a payment section listing every payment
registered against the invoice with its date, journal, payment method,
reference, status and amount, plus the paid amount and the balance due.

The layout follows the standard report design (company header from company
data, purple title bar, information box, dark table header, summary strip,
signature boxes, footer with page numbers).
""",
    'author': 'yasser sherif',
    'license': 'LGPL-3',
    'depends': ['account'],
    'data': [
        'report/ir_actions_report.xml',
        'report/invoice_payment_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
