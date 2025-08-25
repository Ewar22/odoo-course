# -*- coding: utf-8 -*-
{
    'name': 'Grades Manager',
    'summary': 'Handkles grades among students and courses',
    'description': 'HanHandkles grades among students and coursesdles ',
    'author': 'Eduard Montano',
    'category': 'Base',
    'version': '16.0.0.1',
    'depends': ['base'], ## archivos o modelos dependientes algunas otras fucnionalidades
    'data': [
        'security/ir.model.access.csv',
        'views/grades_manager_menus.xml',
        'views/grades_course_views.xml',
    ], ## vistas
    'license': 'AGPL-3',
    'application': True,
    'installable': True,
    'auto_install': False,
}