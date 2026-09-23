class Student:

    _key = object()

    def __init__(self, builder: "Student.Builder", _key=None):

        if _key is not Student._key:
            raise TypeError(
                "Use Student.get_builder()...build()"
            )

        self.name = builder.name
        self.age = builder.age
        self.psp = builder.psp
        self.university_name = builder.university_name
        self.batch = builder.batch
        self.id = builder.id
        self.grad_year = builder.grad_year
        self.phn_number = builder.phn_number

    @staticmethod
    def get_builder() :
        return Student.Builder()

    class Builder:

        def __init__(self):
            self._name = ""
            self._age = 0
            self._psp = 0.0
            self._university_name = ""
            self._batch = ""
            self._id = 0
            self._grad_year = 0
            self._phn_number = ""

        def set_name(self, name):
            self._name = name
            return self

        def set_age(self, age):
            self._age = age
            return self

        def set_psp(self, psp) :
            self._psp = psp
            return self

        def set_university_name(self, university_name: str) :
            self._university_name = university_name
            return self

        def set_batch(self, batch) :
            self._batch = batch
            return self

        def set_id(self, id) :
            self._id = id
            return self

        def set_grad_year(self, grad_year) :
            self._grad_year = grad_year
            return self

        def set_phn_number(self, phn_number):
            self._phn_number = phn_number
            return self

        @property
        def name(self):
            return self._name

        @property
        def age(self):
            return self._age

        @property
        def psp(self):
            return self._psp

        @property
        def university_name(self):
            return self._university_name

        @property
        def batch(self):
            return self._batch

        @property
        def id(self):
            return self._id

        @property
        def grad_year(self):
            return self._grad_year

        @property
        def phn_number(self):
            return self._phn_number

        def build(self):

            if self._grad_year < 2020:
                raise ValueError(
                    "Graduation year must be 2020 or later"
                )

            if self._grad_year > 2022:
                raise ValueError(
                    "Grad year cannot be greater than 2022"
                )

            return Student(self, Student._key)

    def __str__(self):
        return (
            f"Name: {self.name}, "
            f"Age: {self.age}, "
            f"PSP: {self.psp}, "
            f"University: {self.university_name}, "
            f"Batch: {self.batch}, "
            f"ID: {self.id}, "
            f"Graduation Year: {self.grad_year}, "
            f"Phone Number: {self.phn_number}"
        )