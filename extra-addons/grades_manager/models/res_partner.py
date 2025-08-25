from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'
    # aqui no se usa name ya que es heredado se uda _inherit
    #_order = 'email' para ordenar en vista como se visualizan

    is_teacher = fields.Boolean(string="Is a Teacher")
