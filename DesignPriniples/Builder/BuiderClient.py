from builder import builder
from student import student
class main:
    
        # b1 = builder()
        # b1.name = "John Doe"
        # b1.age = 20
        # b1.psp = 3.5
        # b1.set_grad_year(2021)
        # s = student(b1)
        # print(s.__str__())

        # b2 = student.get_builder().set_age(22).set_grad_year(2022).set_name("Jane Smith").set_psp(3.8)
        # s1 = student(b2)
        # print(s1.__str__())

        s2 = student.get_builder().set_age(19).set_grad_year(2023).set_name("Alice Johnson").set_psp(3.9).build()
        print(s2.__str__())

if(__name__ == "__main__"):
    main()