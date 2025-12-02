# -*- coding: utf-8 -*-

from odoo import models, fields, api


class GymMember(models.Model):
    _name = 'gym.member'
    _description = 'Membro da Academia'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nome', required=True, tracking=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Telefone')
    birth_date = fields.Date(string='Data de Nascimento')
    registration_date = fields.Date(
        string='Data de Cadastro',
        default=fields.Date.today,
        required=True
    )
    active = fields.Boolean(string='Ativo', default=True)
    notes = fields.Text(string='Observações')

    @api.depends('name')
    def _compute_display_name(self):
        for record in self:
            record.display_name = record.name
