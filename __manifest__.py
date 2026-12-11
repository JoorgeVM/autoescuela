# -*- coding: utf-8 -*-
{
    'name': "Autoescuela",
    'summary': "Gestión de autoescuelas, profesores, alumnos y exámenes",
    'description': "Módulo para la gestión de una red de autoescuelas en Odoo 17",
    'author': "Jorge y Santiago / Grupo",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['base'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/views.xml',
        'report/autoescuela_report.xml',
    ],
    'application': True,
    'installable': True,
}

