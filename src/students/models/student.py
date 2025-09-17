from odoo import models,fields,Command,api

class Student(models.Model):
    _name = "student.student"
    _description = "Student Malumotlari"

    # bog'lanishlar

    group_id = fields.Many2one("group.group")

    full_name = fields.Char(string="Talaba toliq ismi ",required=True)
    middle_name = fields.Char(string="Talaba otasi ismi ",required=True)

    gender = fields.Selection([
        ("male","Male"),
        ("female","Female"),
    ],required=True)

    date_birth = fields.Date(string="Tug'ilgan sanasi",required=True)

    # age = fields.Char(string="Yoshi" ,compute="_compute_age")

    id_number = fields.Char(string="ID raqam ",required=True)

    # Aloqa Malumotlari

    phone = fields.Char(string="Telefon raqam",required=True)
    alternative_phone = fields.Char(string="qo'shimcha telefon raqam")

    address = fields.Char(string="Address",required=True)

    registration_date = fields.Date(default=fields.datetime.now(),readonly=True)
    status = fields.Selection([
        ("active","Active"),
        ("graduated","Graduated"),
        ("cancelled","Cancelled"),
    ])

    sequence=fields.Integer()






    # students_list = fields.Many2many("student.student",compute="_compute_students_list")


    # def _compute_students_list(self):
    #     for record in self:
    #         students_list = self.env["student.student"].search([])
    #         students_list_ids = students_list.ids
    #
    #         record.students_list = [
    #             Command.set(students_list_ids)
    #         ]

    @api.depends("full_name")
    def _compute_display_name(self):
        for record in self:
            record.display_name = record.full_name


