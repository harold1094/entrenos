# -*- coding: utf-8 -*-
from odoo import models, fields, api

class EntrenosRutina(models.Model):
    _name = 'entrenos.rutina'
    _description = 'Rutina de entrenamiento'

    name = fields.Char(string='Nombre de la rutina', required=True)
    objective = fields.Selection(
        [
            ('fuerza', 'Fuerza'),
            ('hipertrofia', 'Hipertrofia'),
            ('resistencia', 'Resistencia'),
            ('perdida_peso', 'Pérdida de peso'),
            ('movilidad', 'Movilidad'),
        ],
        string='Objetivo',
        required=True,
        default='hipertrofia'
    )
    difficulty = fields.Selection(
        [
            ('baja', 'Baja'),
            ('media', 'Media'),
            ('alta', 'Alta'),
        ],
        string='Dificultad',
        default='media'
    )
    duration_minutes = fields.Integer(string='Duración (min)')
    days_per_week = fields.Integer(string='Días/semana')
    muscle_group = fields.Char(string='Grupo muscular')
    notes = fields.Text(string='Notas')
    active = fields.Boolean(string='Activa', default=True)

    weekly_minutes = fields.Integer(
        string='Minutos totales por semana',
        compute='_compute_weekly_minutes'
    )

    @api.depends('duration_minutes', 'days_per_week')
    def _compute_weekly_minutes(self):
        for record in self:
            record.weekly_minutes = (record.duration_minutes or 0) * (record.days_per_week or 0)
