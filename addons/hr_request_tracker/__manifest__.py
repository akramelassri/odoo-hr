{
    'name': 'HR Request Tracker',
    'version': '17.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Manage and track employee HR requests',
    'description': """
        This module allows employees to submit HR requests and tracks them 
        through a structured workflow.
    """,
    'author': 'Équipe ENSA GINF2',
    'depends': ['base', 'hr', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/hr_request_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}