from odoo import models, fields, api
from datetime import datetime

class AutoArchiveLog(models.Model):
    _name = 'auto.archive.log'
    _description = 'Auto Archive Process Log'

    name = fields.Char(string="Description", required=True)
    action_type = fields.Selection([
        ('exclude_update', 'Updated Excluded Users'),
        ('archive', 'Archived Inactive Users'),
        ('other', 'Other'),
    ], string="Action Type", default='other')
    
    user_ids = fields.Many2many('res.users', string="Affected Users")
    user_count = fields.Integer(string="Number of Users", compute='_compute_user_count', store=True)
    
    create_uid = fields.Many2one('res.users', string="Performed By", readonly=True, default=lambda self: self.env.user)
    create_date = fields.Datetime(string="Date", default=fields.Datetime.now, readonly=True)
    notes = fields.Text(string="Additional Details")

    @api.depends('user_ids')
    def _compute_user_count(self):
        for record in self:
            record.user_count = len(record.user_ids)