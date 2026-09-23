from dataclasses import dataclass


@dataclass
class builder:

    def __init__(self):
        self.name = ""
        self.age = 0
        self.psp = 0.0
        self.university_name = ""
        self.batch = ""
        self.id = 0
        self.grad_year = 0
        self.phn_number = ""

    def set_name(self, name):
        self.name = name
        return self

    def set_age(self, age):
        self.age = age
        return self

    def set_psp(self, psp):
        self.psp = psp
        return self

    def set_university_name(self, university_name):
        self.university_name = university_name
        return self

    def set_batch(self, batch):
        self.batch = batch
        return self

    def set_id(self, id):
        self.id = id
        return self

    def set_grad_year(self, grad_year):
        self.grad_year = grad_year
        return self

    def set_phn_number(self, phn_number):
        self.phn_number = phn_number
        return self

    def build(self):
        from student import student
        return student(self)