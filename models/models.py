from odoo import models, api

class PosSession(models.Model):
    _inherit = 'pos.session'

    @api.model
    def default_get(self, fields):
        res = super(PosSession, self).default_get(fields)
        if 'cash_register_balance_start' in fields:
            res['cash_register_balance_start'] = 0.0

    def action_pos_session_open(self):
        res = super(PosSession, self).action_pos_session_open()
        self.write({'cash_register_balance_start': 0.0})
        return res