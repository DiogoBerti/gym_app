# -*- coding: utf-8 -*-
{
    'name': 'Gym App',
    'version': '16.0.1.0.0',
    'category': 'Services',
    'summary': 'Gestão de Academia',
    'description': """
        Sistema de gestão para academias
        =====================================
        * Gestão de membros
        * Controle de planos
        * Gestão de aulas e turmas
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/gym_training_exercise_data.xml',
        'views/menu_views.xml',
        'views/gym_training_plan_views.xml',
        'views/gym_training_views.xml',
        'views/gym_training_exercise_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
