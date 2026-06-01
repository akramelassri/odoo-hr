from odoo import api, fields, models, _

class HrRequest(models.Model):
    _name = 'hr.request'
    _description = 'HR Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # --- Champs Principaux ---
    name = fields.Char(
        string='Référence', 
        required=True, 
        copy=False, 
        readonly=True, 
        default=lambda self: _('New')
    )
    title = fields.Char(string='Sujet de la demande', required=True, tracking=True)
    
    employee_id = fields.Many2one(
        'hr.employee', 
        string='Employé', 
        required=True, 
        default=lambda self: self.env.user.employee_id,
        readonly=True
    )
    
    request_type = fields.Selection([
        ('certificate', 'Certificat'),
        ('document', 'Demande de Document'),
        ('hr_question', 'Question RH'),
        ('payroll', 'Question Paie'),
        ('other', 'Autre')
    ], string='Type de requête', required=True, tracking=True)
    
    description = fields.Text(string='Description', required=True)
    
    hr_response = fields.Text(string='Réponse RH', tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('in_progress', 'In Progress'),
        ('done', 'Done')
    ], string='Statut', default='draft', tracking=True, required=True)

    # --- Séquence Automatique ---
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('hr.request.sequence') or _('New')
        return super(HrRequest, self).create(vals)

    # --- Actions (Boutons) ---
    def action_submit(self):
        for rec in self:
            rec.state = 'submitted'

    def action_start_processing(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_mark_done(self):
        for rec in self:
            rec.state = 'done'