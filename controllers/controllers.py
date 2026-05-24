# -*- coding: utf-8 -*-
# from odoo import http


# class CatalogoVideoclub(http.Controller):
#     @http.route('/catalogo_videoclub/catalogo_videoclub', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/catalogo_videoclub/catalogo_videoclub/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('catalogo_videoclub.listing', {
#             'root': '/catalogo_videoclub/catalogo_videoclub',
#             'objects': http.request.env['catalogo_videoclub.catalogo_videoclub'].search([]),
#         })

#     @http.route('/catalogo_videoclub/catalogo_videoclub/objects/<model("catalogo_videoclub.catalogo_videoclub"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('catalogo_videoclub.object', {
#             'object': obj
#         })

