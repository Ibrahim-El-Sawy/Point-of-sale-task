# -*- coding: utf-8 -*-
# from odoo import http


# class PosSession(http.Controller):
#     @http.route('/pos_session/pos_session', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/pos_session/pos_session/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('pos_session.listing', {
#             'root': '/pos_session/pos_session',
#             'objects': http.request.env['pos_session.pos_session'].search([]),
#         })

#     @http.route('/pos_session/pos_session/objects/<model("pos_session.pos_session"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('pos_session.object', {
#             'object': obj
#         })

