# -*- coding: utf-8 -*-

from odoo import models, fields, api


class GymTraining(models.Model):
    _name = 'gym.training'
    _description = 'Treino'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nome do Treino', required=True, tracking=True)
    plan_id = fields.Many2one(
        'gym.training.plan',
        string='Plano de Treino',
        required=True,
        tracking=True
    )
    active = fields.Boolean(string='Ativo', default=True)
    notes = fields.Text(string='Observações')
    exercises_ids = fields.Many2many(
        'gym.training.exercise',
        'gym_training_exercise_rel',
        'training_id',
        'exercise_id',
        string='Exercícios'
    )
    type = fields.Selection(
        [
            ('upper', 'Superiores'),
            ('lower', 'Inferiores'),
            ('full', 'Corpo Inteiro')
        ],
        string='Tipo de Treino',
        required=True,
        tracking=True
    ) 
            

    @api.depends('name', 'plan_id')
    def _compute_display_name(self):
        for record in self:
            if record.plan_id:
                record.display_name = f"{record.name} - {record.plan_id.name}"
            else:
                record.display_name = record.name

class GymTrainingExercise(models.Model):
    _name = 'gym.training.exercise'
    _description = 'Exercício de Treino'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Exercício', required=True, tracking=True)
    train_id = fields.Many2one(
        'gym.training',
        string='Treino',
        required=False,
        tracking=True
    )
    series = fields.Integer(string='Séries', required=True, tracking=True)
    repetitions = fields.Char(string='Repetições', required=True, tracking=True)
    types = fields.Selection(
        [
            ('cardio', 'Cardio'), 
            ('shoulder', 'Ombros'), 
            ('arm', 'Braços'), 
            ('chest', 'Peito'), 
            ('back', 'Costas'), 
            ('leg', 'Pernas')
        ],
        string='Tipo de Exercício',
        required=True,
        tracking=True
    )