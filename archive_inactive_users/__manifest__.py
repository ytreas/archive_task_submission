# -*- coding: utf-8 -*-
{
    'name': 'archive_inactive_users',
    'version': '17.0',
    'category': '',
    'summary': 'Automatically archive users inactive for more than 30 days',
    'author': 'Bisesh Koirala',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/archive_user_views.xml',
        'data/archive_user_settings_data.xml',
        'views/archive_user_logs.xml',
        'data/archive_inactive_users_cron.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}