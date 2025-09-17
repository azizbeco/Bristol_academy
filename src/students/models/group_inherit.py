from odoo import models,fields

class Group(models.Model):
    _inherit = "group.group"

    student_id = fields.One2many('student.student','group_id')




