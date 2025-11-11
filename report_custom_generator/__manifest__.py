# -*- coding: utf-8 -*-
{
    "name": "Custom Report Generator",
    "summary": "Houses all custom-generated PDF reports for the company.",
    "version": "16.0.1.0.0",
    "category": "Reporting",
    "author": "DPS-2025",
    "website": "",
    "depends": [
        "purchase_stock",
        "purchase_request",
        "custom_make_for_shortfall",
    ],
    "data": [
        'data/sequence.xml',
        'report/purchase_report.xml',
        'report/purchase_template.xml',
        'report/picking_report.xml', 
        'report/picking_template.xml',
        'report/delivery_report.xml',
        'report/delivery_template.xml',
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}