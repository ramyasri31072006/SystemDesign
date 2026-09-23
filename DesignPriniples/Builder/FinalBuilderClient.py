from FinalBuilderClass import Student
class main:
    s1 = (
        Student.get_builder()
        .set_name("John Doe")
        .set_age(20)
        .set_psp(3.5)
        .set_university_name("ABC University")
        .set_batch("2021")
        .set_id(101)
        .set_grad_year(2021)
        .set_phn_number("9876543210")
        .build()
    )

    print(s1)

if(__name__ =="__main__"):
    main()