from odoo import models,fields,api

class Dashboard(models.Model):
    _name = "dashboard.dashboard"
    _description = "dashboard"


    student_count = fields.Integer(compute="_compute_student_count",string="Student soni")

    def _compute_student_count(self):
        student_count = self.env['student.student'].search_count([])
        for record in self:
            record.student_count = student_count



