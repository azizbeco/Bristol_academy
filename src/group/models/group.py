from odoo import models,fields

class Group(models.Model):
    _name = "group.group"
    _description = "group"

    # bog'lanishlar
    # course_id = fields.Many2one("course.course",string="Kurslar ro'yxati")

    name = fields.Char(string="Kursi nomi",required=True)
    registration_date = fields.Date(default=fields.datetime.now(),readonly=True)


    def _compute_display_name(self):
        for record in self:
            record.display_name = record.name






