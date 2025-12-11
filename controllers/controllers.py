# -*- coding: utf-8 -*-
# from odoo import http


# class /var/lib/odoo/addons/18.0/entrenos(http.Controller):
#     @http.route('//var/lib/odoo/addons/18.0/entrenos//var/lib/odoo/addons/18.0/entrenos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('//var/lib/odoo/addons/18.0/entrenos//var/lib/odoo/addons/18.0/entrenos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('/var/lib/odoo/addons/18.0/entrenos.listing', {
#             'root': '//var/lib/odoo/addons/18.0/entrenos//var/lib/odoo/addons/18.0/entrenos',
#             'objects': http.request.env['/var/lib/odoo/addons/18.0/entrenos./var/lib/odoo/addons/18.0/entrenos'].search([]),
#         })

#     @http.route('//var/lib/odoo/addons/18.0/entrenos//var/lib/odoo/addons/18.0/entrenos/objects/<model("/var/lib/odoo/addons/18.0/entrenos./var/lib/odoo/addons/18.0/entrenos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('/var/lib/odoo/addons/18.0/entrenos.object', {
#             'object': obj
#         })

