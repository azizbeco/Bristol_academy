from odoo import models,fields

class Group(models.Model):
    _inherit = "group.group"

    course_id = fields.Many2one("course.course")



