{
    'name': "ttttt",
    'version': '18.0.0',
    'summary': 'Set POS opening cash to zero by default',
    'category': 'Point of Sale',

    'depends': [
        'point_of_sale',
        'base',
        'web',
    ],


    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],

    'installable': True,
    'application': False,
}
