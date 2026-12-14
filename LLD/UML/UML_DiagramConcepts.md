# UML Class Diagrams – Detailed Revision Guide
## Association Classes and Six Essential Class-Diagram Concepts

A simple, practical guide for learning and revising UML class diagrams with Java examples.

---

## Table of Contents

1. [Quick reminder: What is a UML class diagram?](#1-quick-reminder-what-is-a-uml-class-diagram)
2. [Association Class](#2-association-class)
3. [Abstract Classes](#3-abstract-classes)
4. [Interfaces](#4-interfaces)
5. [Generalization (Inheritance)](#5-generalization-inheritance)
6. [Realization (Interface Implementation)](#6-realization-interface-implementation)
7. [Visibility](#7-visibility)
8. [Static Members](#8-static-members)
9. [How to read a class diagram](#9-how-to-read-a-class-diagram)
10. [Common mistakes](#10-common-mistakes)
11. [Quick revision sheet](#11-quick-revision-sheet)
12. [Practice exercises](#12-practice-exercises)

---

# 1. Quick reminder: What is a UML class diagram?

A UML class diagram shows the **static structure** of a system. It describes:

- The classes in the system.
- The data (attributes) each class stores.
- The operations (methods) each class provides.
- The relationships between classes.

A typical UML class is drawn as a rectangle with three sections:

```text
+-----------------------------+
|           Student           |  <- Class name
+-----------------------------+
| - studentId: int            |  <- Attributes
| - name: String              |
+-----------------------------+
| + enroll(): void            |  <- Operations / methods
| + getName(): String         |
+-----------------------------+
```

The three sections are:

1. **Class name** – for example, `Student`.
2. **Attributes** – the information stored by the class.
3. **Operations** – the actions the class can perform.

In UML, an attribute is commonly written as:

```text
visibility name: Type
```

An operation is commonly written as:

```text
visibility methodName(parameter: Type): ReturnType
```

Example:

```text
- age: int
+ getAge(): int
+ setAge(age: int): void
```

---

# 2. Association Class

## 2.1 What problem does an Association Class solve?

Sometimes two classes have a relationship, and **the relationship itself has information that we need to store**.

In that case, we can introduce an Association Class.

Think of this question:

> Does this information belong to one object by itself, or does it describe the connection between two objects?

If it describes the connection, an Association Class may be appropriate.

## 2.2 Example: Student and Course

Suppose:

- A student can enroll in many courses.
- A course can have many students.
- We need to store the date on which a student enrolled in a course.
- We also need to store that student's grade in that course.

The main classes are:

- `Student`
- `Course`

But where should `enrollmentDate` and `grade` go?

They do not describe the student in general. A student can enroll in several courses on different dates and receive a different grade in each course.

They do not describe the course in general either. Different students can enroll on different dates and receive different grades.

They describe the **Student–Course relationship**.

So we introduce an Association Class called `Enrollment`.

## 2.3 Conceptual UML diagram

```text
+----------------+       many       many       +----------------+
|    Student     |-----------------------------|     Course     |
+----------------+                             +----------------+
| studentId: int |                             | courseId: int  |
| name: String   |                             | name: String   |
+----------------+                             +----------------+
                       . . . . . . . .
                              |
                    +----------------------+
                    |      Enrollment      |
                    +----------------------+
                    | enrollmentDate: Date |
                    | grade: String        |
                    +----------------------+
```

**Important UML notation:** In a formal UML class diagram, an Association Class is shown as a class rectangle connected to the association line using a dashed line. The diagram above is a simplified conceptual sketch of that idea.

## 2.4 Java implementation

```java
import java.time.LocalDate;

class Student {
    private int studentId;
    private String name;
}

class Course {
    private int courseId;
    private String name;
}

class Enrollment {
    private Student student;
    private Course course;
    private LocalDate enrollmentDate;
    private String grade;
}
```

Each `Enrollment` object represents one student's enrollment in one course.

For example:

```text
Enrollment 1:
Student = Asha
Course = Java
Enrollment date = 2026-01-10
Grade = A

Enrollment 2:
Student = Asha
Course = Database Systems
Enrollment date = 2026-02-02
Grade = B
```

Asha's enrollment date and grade can differ from one course to another.

## 2.5 Another example: Professor and Department

Suppose:

- A professor can work in one or more departments.
- A department can have multiple professors.
- We need to store the date when a professor joined each department.
- We need to store the professor's position in each department.

Use:

```java
class Professor {
    private String name;
}

class Department {
    private String name;
}

class DepartmentAssignment {
    private Professor professor;
    private Department department;
    private LocalDate joiningDate;
    private String position;
}
```

Why not put `joiningDate` and `position` in `Professor`?

Because the same professor may have different joining dates and positions in different departments.

For example:

| Professor | Department | Joining date | Position |
|---|---|---|---|
| Ravi | Computer Science | Jan 2022 | Professor |
| Ravi | Mathematics | Jun 2024 | Department Head |

The information depends on the particular professor–department pairing.

## 2.6 When should you consider an Association Class?

Consider one when:

- Two classes have an association, often many-to-many.
- The relationship has its own attributes or behavior.
- Those attributes cannot accurately be stored on either endpoint class alone.

Common examples:

| Two related classes | Association Class | Relationship information |
|---|---|---|
| Student – Course | Enrollment | enrollment date, grade |
| Employee – Project | ProjectAssignment | role, hours worked |
| Doctor – Patient | Appointment | date, diagnosis |
| Customer – Product | OrderItem / PurchaseItem | quantity, purchase price |

In a real e-commerce system, `Order` and `OrderItem` are often better domain concepts than a direct Customer–Product association.

## 2.7 Multiplicity reminder

For a many-to-many Student–Course relationship:

```text
Student  0..* ---------------- 0..*  Course
```

- A student can be associated with zero or many courses.
- A course can be associated with zero or many students.

Each `Enrollment` instance connects exactly one student with exactly one course.

The minimum values depend on the business rules. If every student must take at least one course, the Student-to-Course multiplicity would be `1..*` rather than `0..*`.

### Remember

**If the relationship itself has important data, consider an Association Class.**

---

# 3. Abstract Classes

## 3.1 What is an abstract class?

An abstract class is a class that is intended to act as a base for other classes. You cannot create an object directly from it.

It can contain:

- Attributes.
- Constructors.
- Abstract methods (methods without an implementation).
- Concrete methods (methods with an implementation).

Use an abstract class when related classes share some common state or behavior, but the general parent concept should not be instantiated directly.

## 3.2 Example: Vehicle

Suppose a system has:

- Car
- Bike
- Truck

All are vehicles, but each type starts differently.

```java
abstract class Vehicle {
    protected String brand;

    abstract void start();

    void stop() {
        System.out.println("Vehicle stopped");
    }
}

class Car extends Vehicle {
    @Override
    void start() {
        System.out.println("Car starts");
    }
}

class Bike extends Vehicle {
    @Override
    void start() {
        System.out.println("Bike starts");
    }
}
```

Here:

- `Vehicle` is abstract.
- `start()` is abstract because each vehicle type supplies its own implementation.
- `stop()` is concrete because the shared implementation is suitable for all vehicles.
- `Car` and `Bike` extend `Vehicle`.

You cannot write:

```java
Vehicle vehicle = new Vehicle(); // Compilation error
```

But you can write:

```java
Vehicle car = new Car();
Vehicle bike = new Bike();
```

## 3.3 UML notation for an abstract class

A class can be shown as abstract by writing its name in *italics* in UML. An abstract operation is also written in *italics*.

Another common notation is to add `{abstract}`.

```text
+--------------------------------+
|          Vehicle               |
|          {abstract}            |
+--------------------------------+
| # brand: String                |
+--------------------------------+
| + start(): void                |
|   {abstract}                   |
| + stop(): void                 |
+--------------------------------+
```

The italic style is the standard visual convention; `{abstract}` is an alternative explicit label.

## 3.4 When should you use an abstract class?

Use one when:

- Several classes share common attributes or behavior.
- You want to define some behavior that subclasses must implement.
- A general parent object should not be created directly.

Do not create an abstract class just because two classes happen to have similar names. There should be a meaningful shared concept.

### Remember

**Abstract class = shared base with incomplete behavior that subclasses complete.**

---

# 4. Interfaces

## 4.1 What is an interface?

An interface defines a contract: it says what operations a class promises to provide.

It focuses on **what an object can do**, rather than on shared object state.

For example, different types of payment can all support a `pay()` operation:

- Credit card payment.
- UPI payment.
- Cash payment.

Their implementations are different.

## 4.2 Java example

```java
interface Payment {
    void pay(double amount);
}

class CreditCardPayment implements Payment {
    @Override
    public void pay(double amount) {
        System.out.println("Paid by credit card: " + amount);
    }
}

class UpiPayment implements Payment {
    @Override
    public void pay(double amount) {
        System.out.println("Paid by UPI: " + amount);
    }
}

class CashPayment implements Payment {
    @Override
    public void pay(double amount) {
        System.out.println("Paid by cash: " + amount);
    }
}
```

The interface declares the contract:

```java
void pay(double amount);
```

Each implementing class provides its own implementation.

You can use the interface as a reference type:

```java
Payment payment = new UpiPayment();
payment.pay(500);
```

## 4.3 UML notation for an interface

A UML interface can be shown using the `<<interface>>` stereotype.

```text
+-----------------------------+
|       <<interface>>         |
|           Payment           |
+-----------------------------+
| + pay(amount: double): void |
+-----------------------------+
```

A class that implements the interface must provide the required operations, unless that class is itself abstract.

## 4.4 Interface vs Abstract Class

| Abstract class | Interface |
|---|---|
| Represents a shared base type | Represents a contract or capability |
| Can have instance fields | Fields declared in an interface are constants (`public static final`) |
| Can have constructors | Cannot be instantiated and has no constructors |
| Can have abstract and concrete methods | Can have abstract methods, and also default, static, and private methods in modern Java |
| A class can extend only one class | A class can implement multiple interfaces |

Example:

```java
class SmartPhone extends Device implements Camera, Payment {
    // Implement required methods
}
```

A class can extend one class and implement multiple interfaces.

## 4.5 When should you use an interface?

Use an interface when:

- Different classes should follow the same contract.
- The classes may not share a common parent implementation.
- You want code to depend on an abstraction rather than a specific implementation.
- A class needs to support multiple capabilities.

### Remember

**Interface = contract that implementing classes agree to follow.**

---

# 5. Generalization (Inheritance)

## 5.1 What is Generalization?

Generalization is the UML term for an inheritance relationship.

It represents an **IS-A** relationship.

For example:

- Car IS A Vehicle.
- Bike IS A Vehicle.
- Dog IS An Animal.

The more general class is called the parent or superclass. The specialized classes are called child classes or subclasses.

## 5.2 Java example

```java
class Animal {
    void eat() {
        System.out.println("Animal eats");
    }
}

class Dog extends Animal {
    void bark() {
        System.out.println("Dog barks");
    }
}

class Cat extends Animal {
    void meow() {
        System.out.println("Cat meows");
    }
}
```

`Dog` and `Cat` inherit the behavior of `Animal`.

```java
Dog dog = new Dog();
dog.eat();
dog.bark();
```

## 5.3 UML notation

Generalization uses a **solid line with a hollow triangle**. The triangle points toward the parent (more general) class.

```text
              +----------------+
              |     Animal     |
              +----------------+
                      △
                      |
             ----------+----------
             |                   |
     +---------------+   +---------------+
     |      Dog      |   |      Cat      |
     +---------------+   +---------------+
```

The hollow triangle points to `Animal`.

## 5.4 How to identify inheritance in requirements

Look for a genuine IS-A relationship:

- A Car is a Vehicle.
- A Manager is an Employee.
- A SavingsAccount is a BankAccount.

Be careful:

- A Car HAS an Engine is not inheritance.
- A Student HAS a Course is not inheritance.
- A Library HAS Books is not inheritance.

Those are relationships other than generalization.

## 5.5 When should you use inheritance?

Use inheritance when:

- The child is genuinely a specialized type of the parent.
- The child can be used wherever the parent is expected.
- The shared parent behavior and data make sense for all subclasses.

Avoid inheritance just to reuse a few lines of code. Composition or delegation may be a better design.

### Remember

**Generalization = IS-A = inheritance.**

---

# 6. Realization (Interface Implementation)

## 6.1 What is Realization?

Realization is the UML relationship used when a class implements an interface.

The interface specifies a contract. The class realizes that contract by implementing its operations.

In Java:

- `extends` is used for class inheritance.
- `implements` is used for interface implementation.

## 6.2 Java example

```java
interface Printable {
    void print();
}

class Invoice implements Printable {
    @Override
    public void print() {
        System.out.println("Printing invoice");
    }
}

class Report implements Printable {
    @Override
    public void print() {
        System.out.println("Printing report");
    }
}
```

Both `Invoice` and `Report` implement the `Printable` contract.

## 6.3 UML notation

Realization uses a **dashed line with a hollow triangle**. The triangle points toward the interface.

```text
       <<interface>>
          Printable
       +-------------+
       | + print()   |
       +-------------+
              △
              |
              |  dashed line
       - - - -+ - - - -
          /         \
         /           \
+-------------+  +-------------+
|   Invoice   |  |    Report   |
+-------------+  +-------------+
| + print()   |  | + print()   |
+-------------+  +-------------+
```

The hollow triangle points to `Printable`, the interface being implemented.

## 6.4 Generalization vs Realization

| Generalization | Realization |
|---|---|
| Represents inheritance | Represents implementation of a contract |
| Solid line | Dashed line |
| Hollow triangle points to parent class | Hollow triangle points to interface |
| Java: `extends` | Java: `implements` |

### Remember

**Generalization = solid line + hollow triangle.**

**Realization = dashed line + hollow triangle.**

In both cases, the hollow triangle points toward the more general type or interface.

---

# 7. Visibility

## 7.1 What is Visibility?

Visibility describes who can access a class's attributes and operations.

UML uses symbols before attribute and operation names.

| UML symbol | Visibility | Meaning |
|---|---|---|
| `+` | Public | Accessible from anywhere the type is accessible |
| `-` | Private | Accessible only inside the declaring class |
| `#` | Protected | Accessible in the declaring class and its subclasses, subject to language rules |
| `~` | Package | Accessible within the same package in UML |

## 7.2 UML example

```text
+--------------------------------+
|            Student             |
+--------------------------------+
| - studentId: int               |
| - name: String                 |
| # department: String           |
| + email: String                |
+--------------------------------+
| + getName(): String            |
| + setName(name: String): void  |
| - validateName(): boolean      |
+--------------------------------+
```

Interpretation:

- `- studentId: int` – private attribute.
- `# department: String` – protected attribute.
- `+ email: String` – public attribute.
- `+ getName(): String` – public method.
- `- validateName(): boolean` – private method.

## 7.3 Java example

```java
class Student {
    private int studentId;
    private String name;

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    protected void displayDepartment() {
        System.out.println("Department details");
    }
}
```

Java access modifiers are similar, but do not map perfectly to every UML rule:

- `public` corresponds to `+`.
- `private` corresponds to `-`.
- `protected` corresponds to `#`.
- Java's package-private access (no modifier) is commonly shown as `~`.

## 7.4 Why is visibility important?

Visibility supports encapsulation.

For example, keeping a bank account's balance private prevents unrelated classes from changing it directly.

```java
class BankAccount {
    private double balance;

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public double getBalance() {
        return balance;
    }
}
```

The class controls how its internal data is accessed and modified.

### Remember

- `+` = public
- `-` = private
- `#` = protected
- `~` = package

---

# 8. Static Members

## 8.1 What is a static member?

A static attribute or operation belongs to the **class itself**, rather than to each individual object.

For example, suppose every student object needs a student ID, and the system maintains a shared count of how many Student objects have been created.

- `studentId` is different for each student.
- `studentCount` is shared by the class.

## 8.2 Java example

```java
class Student {
    private int studentId;
    private static int studentCount = 0;

    Student(int studentId) {
        this.studentId = studentId;
        studentCount++;
    }

    public static int getStudentCount() {
        return studentCount;
    }
}
```

Usage:

```java
Student s1 = new Student(101);
Student s2 = new Student(102);

System.out.println(Student.getStudentCount()); // 2
```

`studentCount` is shared. There is one class-level variable, not a separate copy for each object.

## 8.3 UML notation for static members

UML commonly represents static attributes and operations by **underlining** their names.

```text
+--------------------------------+
|            Student             |
+--------------------------------+
| - studentId: int                |
| _ studentCount: int _          |
+--------------------------------+
| + getStudentCount(): int        |
|   (underlined)                  |
+--------------------------------+
```

In an actual UML diagram, underline the static member name itself. Some tools also allow `{static}` as an explicit label.

## 8.4 Static vs Instance members

| Static member | Instance member |
|---|---|
| Belongs to the class | Belongs to an object |
| Shared by all instances | Each object has its own instance state |
| Accessed using class name (recommended) | Accessed using an object reference |
| Declared with `static` in Java | Declared without `static` in Java |

Example:

```java
class Employee {
    private int employeeId;           // Instance attribute
    private static String company;    // Static attribute
}
```

Each employee has their own `employeeId`, but all employees share the class-level `company` value.

## 8.5 When should you use static?

Use static for data or behavior that genuinely belongs to the class as a whole, such as:

- A shared counter.
- Constants.
- Utility methods that do not need object state.
- Factory methods in suitable designs.

Do not make a field static simply because it is convenient. If each object needs its own value, it should normally be an instance field.

### Remember

**Static = belongs to the class, not to an individual object.**

---

# 9. How to read a class diagram

When looking at a UML class diagram, use this order:

1. Read the class names.
2. Read the attributes and their types.
3. Read the operations and their return types.
4. Check visibility symbols.
5. Check whether a class or operation is abstract.
6. Check for underlined static members.
7. Read the relationship lines and their arrowheads.
8. Read multiplicity values at both ends.

## Important relationship symbols

| Relationship | UML notation | Meaning |
|---|---|---|
| Association | Solid line | Structural connection between classes |
| Dependency | Dashed line with open arrow | One class temporarily uses another |
| Aggregation | Solid line with hollow diamond at whole end | Whole groups parts with independent lifecycles |
| Composition | Solid line with filled diamond at whole end | Whole owns the lifecycle of its parts |
| Generalization | Solid line with hollow triangle | Inheritance / IS-A |
| Realization | Dashed line with hollow triangle | Class implements interface |

The diamond is placed at the **whole/container** end. The triangle points toward the parent class or interface.

## Multiplicity quick reminder

Multiplicity tells you how many objects can participate in a relationship.

| Notation | Meaning |
|---|---|
| `1` | Exactly one |
| `0..1` | Zero or one |
| `*` or `0..*` | Zero or many |
| `1..*` | One or many |
| `2..5` | Between two and five |

Example:

```text
Customer 1 ---------------- 0..* Order
```

Read both ends:

- One Customer can have zero or many Orders.
- Each Order belongs to exactly one Customer.

The multiplicity written near a class describes how many objects of that class can be connected to one object at the opposite end.

---

# 10. Common mistakes

## Mistake 1: Putting relationship data in the wrong class

If a student has a different grade in every course, `grade` does not belong directly in `Student` or `Course`. It belongs in `Enrollment`.

## Mistake 2: Thinking every interface is an abstract class

An interface defines a contract. An abstract class can provide shared state and implementation. They solve related but different design problems.

## Mistake 3: Confusing Generalization and Realization

- `extends` a class → Generalization.
- `implements` an interface → Realization.

## Mistake 4: Drawing the triangle in the wrong direction

The hollow triangle points toward the parent class or interface, not toward the child implementation.

## Mistake 5: Thinking private means no one can use the data

Other classes cannot access a private member directly, but they may use public methods provided by its class.

## Mistake 6: Thinking every Java `static` member is an object member

Static members belong to the class, not to each instance.

## Mistake 7: Assuming Java syntax alone determines a UML relationship

A Java field, constructor parameter, or `new` expression can be a clue, but the UML relationship depends on the meaning and lifecycle in the domain model.

---

# 11. Quick revision sheet

| Topic | Simple meaning | UML clue | Java clue |
|---|---|---|---|
| Association Class | The relationship has its own data or behavior | Class connected to association line by dashed line | A class such as `Enrollment` holding references to both sides |
| Abstract Class | Shared base that cannot be instantiated directly | Abstract class name / operation in italics | `abstract class` |
| Interface | Contract a class agrees to follow | `<<interface>>` | `interface` |
| Generalization | IS-A / inheritance | Solid line + hollow triangle | `extends` |
| Realization | Implements an interface | Dashed line + hollow triangle | `implements` |
| Visibility | Who can access a member | `+`, `-`, `#`, `~` | `public`, `private`, `protected`, package-private |
| Static | Belongs to the class | Underlined member | `static` |

## Seven questions to ask yourself

1. Does the relationship itself have data? Consider an Association Class.
2. Do related classes share a common base with some incomplete behavior? Consider an Abstract Class.
3. Do unrelated classes need to follow the same contract? Consider an Interface.
4. Is there a genuine IS-A relationship? Consider Generalization.
5. Is a class implementing an interface? Use Realization in UML.
6. Who should be allowed to access this member? Choose Visibility.
7. Does this value belong to every object separately or to the class as a whole? Choose Instance or Static.

---

# 12. Practice exercises

Try these before checking the suggested answers.

## Exercise 1: Course enrollment

A student can enroll in many courses. A course can have many students. The system stores the enrollment date and final grade for each student in each course.

Questions:

1. What are the main classes?
2. Do you need an Association Class? What would you call it?
3. Where should `finalGrade` be stored?
4. What is the multiplicity between Student and Course if either can exist without an enrollment?

## Exercise 2: Payment methods

A system supports Card Payment, UPI Payment, and Cash Payment. Each payment type must provide a `pay()` operation, but each one performs payment differently.

Questions:

1. Would you use an interface, an abstract class, or both?
2. What would you name the interface?
3. What UML relationship connects each payment class to the interface?

## Exercise 3: Vehicles

A system has Car, Bike, and Truck. All vehicles have a brand and can stop. Each vehicle type starts differently.

Questions:

1. What is the parent class?
2. Should it be abstract?
3. Which UML relationship connects Car to Vehicle?
4. Which methods might be abstract and concrete?

## Exercise 4: Visibility

A BankAccount has a balance. The balance should not be modified directly by other classes. Other classes should be able to deposit money and read the balance through methods.

Questions:

1. What visibility should `balance` have?
2. What visibility should `deposit()` have?
3. What visibility should `getBalance()` have?

## Exercise 5: Static members

A system creates many Employee objects. Each employee has a unique employee ID. The company name is the same for all employees.

Questions:

1. Should `employeeId` be static?
2. Should `companyName` be static?
3. How would you show a static attribute in UML?

---

## Suggested answers

<details>
<summary>Exercise 1 – Course enrollment</summary>

1. `Student`, `Course`, and `Enrollment`.
2. Yes. `Enrollment` represents one student's enrollment in one course.
3. Store `finalGrade` in `Enrollment`, because it depends on the student–course pairing.
4. `0..*` at both ends if students and courses may exist before anyone enrolls.

</details>

<details>
<summary>Exercise 2 – Payment methods</summary>

1. An interface is a good fit because each payment type must provide the same contract but has a different implementation. An abstract class could be added if the payment types also share meaningful state or behavior.
2. `Payment`.
3. Realization: a dashed line with a hollow triangle pointing to the `Payment` interface.

</details>

<details>
<summary>Exercise 3 – Vehicles</summary>

1. `Vehicle`.
2. Yes, if the system should not create generic Vehicle objects and each concrete vehicle must define its own start behavior.
3. Generalization: solid line with a hollow triangle pointing to `Vehicle`.
4. `start()` may be abstract; `stop()` may be concrete if its implementation is shared.

</details>

<details>
<summary>Exercise 4 – Visibility</summary>

1. `balance` should be private (`-`).
2. `deposit()` should be public (`+`) if other classes need to deposit money.
3. `getBalance()` should be public (`+`) if other classes need to read the balance.

</details>

<details>
<summary>Exercise 5 – Static members</summary>

1. No. Each employee has a different ID, so it is an instance attribute.
2. Usually yes, if the company name is genuinely shared by all Employee objects in the model.
3. Underline the static attribute name in the UML class compartment. You can also label it `{static}`.

</details>

---

# Final learning checklist

Before moving on, make sure you can:

- [ ] Draw a class with attributes and methods.
- [ ] Identify when a relationship needs an Association Class.
- [ ] Explain an abstract class with a Java example.
- [ ] Explain an interface and its purpose.
- [ ] Distinguish Generalization from Realization.
- [ ] Recognize `+`, `-`, `#`, and `~`.
- [ ] Identify static attributes and operations in UML.
- [ ] Read multiplicities and relationship directions correctly.

**Study tip:** Do not memorize only the symbols. For every relationship, ask what it means in the real business domain. Then choose the UML notation that represents that meaning.
