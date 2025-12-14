from odoo import models, fields, api
from datetime import datetime, timedelta

class ResUsers(models.Model):
    _inherit = 'res.users'
    exclude_from_archive = fields.Boolean(
        string="Exclude from Archive", default=False
    )
    def get_inactive_users(self):
            max_allowed_date = fields.Datetime.now() - timedelta(days=30)
            print("Max Allowed Date:", max_allowed_date)
            admin_group = self.env.ref('base.group_system')
            portal_group = self.env.ref('base.group_portal')
            public_group = self.env.ref('base.group_public')
            inactive_users = self.search([
                ('login_date', '!=', False),
                ('login_date', '<', max_allowed_date),
                ('active', '=', True),
                # Exclude superuser
                ('id', '!=', 1),
                # Exclude from archive flag
                ('exclude_from_archive', '=', False),
                # Exclude users in admin, portal, and public groups
                ('groups_id', 'not in', admin_group.id),
                ('groups_id', 'not in', portal_group.id),
                ('groups_id', 'not in', public_group.id),
            ])
            return inactive_users

    def archive_inactive_users(self):
        inactive_users = self.get_inactive_users()
        if inactive_users:
            inactive_users.write({'active': False})
            log_model = self.env['auto.archive.log']
            log_vals = {
                'name': f"Archived {len(inactive_users)} inactive users",
                'action_type': 'archive',
                'user_ids': [(6, 0, inactive_users.ids)],
                'notes': f"Users archived: {', '.join(inactive_users.mapped('name'))}",
            }
            log_model.create(log_vals)