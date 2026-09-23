from builder import builder


class student:

    @staticmethod
    def get_builder():
        return builder()

    def __init__(self, builder):

        if builder.grad_year < 2020:
            raise ValueError("Graduation year must be 2020 or later.")

        self.name = builder.name
        self.age = builder.age
        self.psp = builder.psp
        self.university_name = builder.university_name
        self.batch = builder.batch
        self.id = builder.id
        self.grad_year = builder.grad_year
        self.phn_number = builder.phn_number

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