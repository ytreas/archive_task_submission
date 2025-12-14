from odoo import models, fields, api

class ArchiveUserSettings(models.Model):
    _name = 'archive.user.settings'
    _description = 'Auto Archive User Settings'

    excluded_user_ids = fields.Many2many(
        'res.users',
        string="Excluded Users",
        domain=[('share', '=', False)],
    )
    
    @api.model
    def create(self, vals):
        existing = self.search([], limit=1)
        if existing:
            return existing
        return super().create(vals)

    def write(self, vals):
        old_users = self.excluded_user_ids
        res = super().write(vals)
        new_users = self.excluded_user_ids

        (new_users - old_users).write({
            'exclude_from_archive': True
        })
        (old_users - new_users).write({
            'exclude_from_archive': False
        })
        affected = new_users or old_users
        if affected:
            log_model = self.env['auto.archive.log']
            log_vals = {
                'name': f"Excluded {len(affected)} users from Auto Archive",
                'action_type': 'exclude_update',
                'user_ids': [(6, 0, affected.ids)],
                'notes': f"Users excluded: {', '.join(affected.mapped('name'))}",
            }
            log_model.create(log_vals)
        return res
