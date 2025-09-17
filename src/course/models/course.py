from odoo import models,fields,api


class Course(models.Model):
    _name = "course.course"
    _description = "course"

    group_ids = fields.One2many("group.group","course_id")

    course_name = fields.Selection([
        ("beginner","Beginner"),
        ("elementary","Elementary"),
        ("intermediate","Intermediate"),
        ("pro_ielts","Pro ielts"),
        ("ielts","Ielts"),
    ],required=True)
    status = fields.Selection([
        ("active","Active"),
        ("passive","Passive"),
    ])

    duration = fields.Selection([
        ("2","2 oy"),
        ("3","3 oy"),
        ("4","4 oy"),
    ],required=True)

    price = fields.Float(string="Tolov summasi" ,required=True)

    @api.depends("course_name")
    def _compute_display_name(self):
        for record in self:
            record.display_name = record.course_name



