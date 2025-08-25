from odoo import models, fields


class GradesCourse(models.Model):
    _name = 'grades.course' ##nombre del modelo
    _description = 'Grades Course' #nombre en visual
    ##_rec_name = ''

    name = fields.Char(string = 'Name')
    student_qty = fields.Integer(string = 'Student quantity')
    grades_average = fields.Float(string = 'Grades avarage')
    description = fields.Text(string = 'Description')
    is_active = fields.Boolean(string = 'Is active')
    course_start = fields.Date(string = 'Course start')
    course_end = fields.Date(string = 'Course end')
    last_evaluation_date = fields.Datetime(string = 'Last evaluation date')
    course_image = fields.Binary(string = 'Image course')
    course_shift = fields.Selection([('day', 'Day'),('night', 'Night')], string = 'Course shift')
    ## day = valor tecnico que se usa en codigo, Day =  se usa o visible en interface