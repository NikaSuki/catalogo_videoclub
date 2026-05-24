# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Pelicula(models.Model):
    _name = 'catalogo.videoclub'
    _description = 'Pelicula de el videoclub'

    #Datos basicos
    name = fields.Char(string = 'Titulo', required = True)
    tipo = fields.Char(string = 'Tipo')
    fecha = fields.Date(string = 'Fecha lanzamiento')
    precio = fields.Float(string = 'Precio')
    ean = fields.Char(string = 'EAN')

    #Datos relacionales
    director_id = fields.Many2One('res.partner', string = 'Director')
    productora_id = fields. Many2One('res.partner', 
                                     string = 'Productora',
                                     domain = [('is_company','=',True)])
    
    #Cargar imagen
    image = fields.Image(string = 'Portada')

    #Campos calculados
    precio_recarga = fields.Float(string = 'Precio recarga',
                      compute = '_precio_recarga',
                      store = True)

    @api.depends('precio')
    def _precio_recarga(self):
        for record in self:
            record.precio_recarga = (record.precio*1.5)

    @api.constrains('precio')
    def _check_precio_recarga(self):
        for record in self:
            if record.precio <=0:
                raise ValidationError('Precio debe ser superior a cero')
            
    @api.onchange('precio')
    def _precio_recarga_onchange(self):
        for record in self:
            record.precio_recarga = record.precio*1.5