# -*- coding: utf-8 -*-

from odoo import models, fields, api


class GymTrainingPlan(models.Model):
    _name = 'gym.training.plan'
    _description = 'Plano de Treino'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nome do Plano', required=True, tracking=True)
    member_id = fields.Many2one(
        'gym.member',
        string='Membro',
        required=False,
        tracking=True
    )
    data_inicio = fields.Date(string='Data Início', required=True, tracking=True)
    data_fim = fields.Date(string='Data Fim', required=True, tracking=True)
    active = fields.Boolean(string='Ativo', default=True)
    notes = fields.Text(string='Observações')
    trainings_ids = fields.Many2many(
        'gym.training',
        'gym_training_plan_training_rel',
        'plan_id',
        'training_id',
        string='Treinos'
    )

    @api.depends('name', 'member_id')
    def _compute_display_name(self):
        for record in self:
            if record.member_id:
                record.display_name = f"{record.name} - {record.member_id.name}"
            else:
                record.display_name = record.name
