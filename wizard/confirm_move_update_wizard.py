from odoo import models, fields, api

class ConfirmMoveUpdateWizard(models.TransientModel):
    _name = 'confirm.move.update.wizard'
    _description = 'Wizard de Confirmación para Actualizar Asiento Contable'

    finalize_id = fields.Many2one('finalize.contributions', string='Liquidación')
    move_id = fields.Many2one('account.move', string='Asiento Existpedestal para camara externaente')
    old_amount = fields.Float(string='Monto Anterior (Bs.)')
    new_amount = fields.Float(string='Monto Nuevo (Bs.)')
    message = fields.Text(string='Mensaje', readonly=True)

    def action_accept_update(self):
        """ El usuario ACEPTA actualizar el asiento con las nuevas diferencias """
        self.ensure_one()
        # Se invoca action_confirm pasando en context la bandera 'force_update_move'
        return self.finalize_id.with_context(force_update_move=True).action_confirm()