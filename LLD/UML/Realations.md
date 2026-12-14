# LLD – Relationships Between Classes

A simple guide to understanding **Dependency, Association, Aggregation, Composition, and Inheritance** with theoretical explanations and Java code examples.

---

## 1. Introduction

In Low-Level Design (LLD), classes don't work independently all the time. They interact with each other and maintain relationships.

Understanding these relationships helps us:

- Identify how classes communicate.
- Decide which class should contain references to other classes.
- Understand object ownership.
- Manage object lifecycles.
- Design maintainable and reusable code.

The important relationships in LLD are:

1. Dependency
2. Association
3. Aggregation
4. Composition
5. Inheritance

---

# 2. Dependency

## What is Dependency?

Dependency represents a relationship where one class temporarily uses or relies on another class to perform an operation.

In simple words:

**Class A depends on Class B when Class A needs Class B to perform a particular task.**

For example:
- A Member uses a Book while borrowing it.
- An OrderService uses a PaymentService to process a payment.
- A ReportGenerator uses a Printer to print a report.

A change in the depended-on class may require changes in the class that uses it.

### Java Implementation

```java
class Book {
    void displayDetails() {
        System.out.println("Book details");
    }
}

class Member {
    void borrowBook(Book book) {
        book.displayDetails();
    }
}
```

### Why is this Dependency?

- `Book` is passed as a method parameter.
- `Member` uses the Book object to perform an operation.
- `Member` relies on the `Book` class, but does not keep a Book reference as an instance field in this example.

### Other common ways a dependency can appear

**1. Method parameter**

```java
void borrowBook(Book book) {
    book.displayDetails();
}
```

**2. Local variable**

```java
void printBook() {
    Book book = new Book();
    book.displayDetails();
}
```

**3. Constructor parameter used but not retained**

```java
class Member {
    Member(Book book) {
        book.displayDetails();
    }
}
```

**4. Calling a static method**

```java
class Member {
    void borrowBook() {
        Book.validateAvailability();
    }
}
```

These are common examples of one class using another. The exact UML model should reflect the intended design and usage.

### UML Representation

A dashed line with an open arrowhead represents dependency.

`Member - - - → Book`

The arrow points from the dependent class (`Member`) to the class it depends on (`Book`).

### Remember

**Dependency = Uses / Relies on**

---

# 3. Association

## What is Association?

Association represents a relationship between two independent classes where one object interacts with or uses another object.

There is no ownership relationship between them.

### Real-world example

**Teacher and Student**

- A Teacher teaches Students.
- A Student learns from Teachers.
- A Teacher can exist without a Student.
- A Student can exist without a Teacher.

Both objects have independent lifecycles.

### Java Implementation

```java
class Student {
    String name;

    Student(String name) {
        this.name = name;
    }
}

class Teacher {
    String name;

    Teacher(String name) {
        this.name = name;
    }

    void teach(Student student) {
        System.out.println(
            name + " is teaching " + student.name
        );
    }
}

public class Main {
    public static void main(String[] args) {

        // Both objects are created independently
        Teacher teacher = new Teacher("John");
        Student student = new Student("David");

        // They interact with each other
        teacher.teach(student);
    }
}
```

### Important points

- Both objects can be created independently.
- One object can use another object.
- Neither object owns the lifecycle of the other.
- They can interact through method parameters or object references.

### UML Representation

A simple solid line represents association.

`Teacher -------- Student`

### Remember

**Association = Uses / Communicates with**

---

# 4. Aggregation

## What is Aggregation?

Aggregation is a special type of association where one class logically contains or groups objects of another class.

However, the contained objects can exist independently of the container.

### Real-world example

**Department and Professor**

- A Department contains multiple Professors.
- Professors can exist independently of a Department.
- A Professor can move from one Department to another.
- If a Department is removed, Professors can still exist.

### Java Implementation

```java
import java.util.*;

class Professor {
    String name;

    Professor(String name) {
        this.name = name;
    }
}

class Department {
    String departmentName;

    List<Professor> professors;

    Department(
        String departmentName,
        List<Professor> professors
    ) {
        this.departmentName = departmentName;

        // Receive already-created Professor objects
        this.professors = professors;
    }

    void displayProfessors() {
        for (Professor professor : professors) {
            System.out.println(professor.name);
        }
    }
}

public class Main {
    public static void main(String[] args) {

        // Create Professors independently
        Professor p1 = new Professor("John");
        Professor p2 = new Professor("David");

        List<Professor> professors = new ArrayList<>();

        professors.add(p1);
        professors.add(p2);

        // Pass existing Professors to Department
        Department department =
            new Department("CSE", professors);

        department.displayProfessors();
    }
}
```

### Important points

- Child objects are created independently.
- Existing objects are passed to the container class.
- The container maintains references to those objects.
- Child objects can exist without the container.
- The container does not own the child's lifecycle.

### UML Representation

A hollow diamond represents aggregation.

`Department ◇-------- Professor`

The hollow diamond is placed near the Department (the whole).

### Remember

**Aggregation = Has / Groups, but doesn't own lifecycle**

---

# 5. Composition

## What is Composition?

Composition is a strong form of association where one class owns the lifecycle of another class.

The contained objects are considered integral parts of the parent object.

### Real-world example

**House and Room**

- A House consists of multiple Rooms.
- Rooms are considered parts of that particular House.
- In this model, Rooms are not independently managed or transferred.
- The House controls the creation and management of its Rooms.

### Java Implementation

```java
import java.util.*;

class Room {
    String roomName;

    Room(String roomName) {
        this.roomName = roomName;
    }
}

class House {

    private List<Room> rooms;

    House() {

        rooms = new ArrayList<>();

        // House creates and owns its Rooms
        rooms.add(new Room("Bedroom"));
        rooms.add(new Room("Kitchen"));
        rooms.add(new Room("Living Room"));
    }

    void displayRooms() {
        for (Room room : rooms) {
            System.out.println(room.roomName);
        }
    }
}

public class Main {
    public static void main(String[] args) {

        // Create House
        House house = new House();

        // House creates its Rooms internally
        house.displayRooms();
    }
}
```

### Important points

- The parent class creates or controls the creation of its components.
- The parent owns the lifecycle of its components.
- Components are not intended to exist independently of their parent in the domain model.
- The parent manages its components.

### UML Representation

A filled diamond represents composition.

`House ◆-------- Room`

The filled diamond is placed near the House (the whole).

### Remember

**Composition = Owns / Controls lifecycle**

Note: In Java, composition does not mean that garbage collection immediately destroys child objects when the parent becomes unreachable. It describes logical ownership and lifecycle, not automatic memory deletion.

---

# 6. Inheritance

## What is Inheritance?

Inheritance represents an IS-A relationship.

One class inherits properties and methods from another class.

It helps us reuse common functionality and represent specialized types.

### Real-world example

**Vehicle, Car and Bike**

- Car IS-A Vehicle.
- Bike IS-A Vehicle.
- Both Car and Bike share common Vehicle properties.

### Java Implementation

```java
class Vehicle {

    String brand;

    void start() {
        System.out.println("Vehicle started");
    }
}

class Car extends Vehicle {

    void drive() {
        System.out.println("Car is driving");
    }
}

class Bike extends Vehicle {

    void ride() {
        System.out.println("Bike is riding");
    }
}

public class Main {
    public static void main(String[] args) {

        Car car = new Car();

        car.brand = "Toyota";
        car.start();
        car.drive();

        Bike bike = new Bike();

        bike.start();
        bike.ride();
    }
}
```

### Important points

- One class inherits from another class.
- Child classes reuse parent functionality.
- It represents an IS-A relationship.
- Java uses the `extends` keyword for class inheritance.

### UML Representation

A hollow triangle represents inheritance.

`Car --------▷ Vehicle`

The triangle points towards the parent class.

### Remember

**Inheritance = IS-A**

---

# 7. Comparison of All Relationships

| Feature | Dependency | Association | Aggregation | Composition | Inheritance |
|---|---|---|---|---|---|
| Meaning | Uses / relies on | Communicates with | Has / Groups | Owns | IS-A |
| Ownership | None implied | None implied | Weak | Strong | Not applicable |
| Lifecycle dependency | No ownership implied | No | No | Yes | Not applicable |
| Typical code clue | Method parameter / local use | Persistent reference or interaction | Collection of independent objects | Owned components | `extends` |
| Example | Member uses Book | Teacher-Student | Department-Professor | House-Room | Car-Vehicle |
| UML symbol | Dashed arrow | Simple line | Hollow diamond | Filled diamond | Hollow triangle |

---

# 8. Association vs Aggregation vs Composition – Code Comparison

Consider the relationship between Team and Player.

### Association

Team simply uses Player.

```java
class Team {

    void train(Player player) {
        player.play();
    }
}
```

### Aggregation

Team stores references to independently created Players.

```java
class Team {

    List<Player> players;

    Team(List<Player> players) {
        this.players = players;
    }
}
```

### Composition

Team creates and manages its Players.

```java
class Team {

    private List<Player> players;

    Team() {
        players = new ArrayList<>();

        players.add(new Player());
        players.add(new Player());
    }
}
```

The code structure alone doesn't determine the relationship. The actual ownership and lifecycle requirements determine whether it is association, aggregation, or composition.

---

# 9. How to Identify Relationships While Solving LLD Problems

Whenever you receive an LLD problem, ask yourself these questions.

### Question 1: Does one class temporarily use another to perform an operation?

If yes, think about Dependency.

Example: Member uses Book as a method parameter.

### Question 2: Do these classes simply interact or maintain a relationship?

If yes, think about Association.

Example: Teacher and Student.

### Question 3: Does one class contain references to independently existing objects?

If yes, think about Aggregation.

Example: Department and Professor.

### Question 4: Does one class own and control the lifecycle of its components?

If yes, think about Composition.

Example: House and Room.

### Question 5: Is one class a specialized version of another?

If yes, think about Inheritance.

Example: Car and Vehicle.

---

# 10. Important Clarifications

### 1. Does passing an object through a constructor always mean Aggregation?

No.

Constructor injection alone does not determine the relationship.

A constructor can receive an object in association, aggregation, or composition.

The deciding factor is ownership and lifecycle.

### 2. Does creating an object inside a class always mean Composition?

Not necessarily.

What matters is whether the class owns and controls that object's lifecycle.

### 3. Can Association use a constructor?

Yes.

```java
class Teacher {

    private Student student;

    Teacher(Student student) {
        this.student = student;
    }
}
```

This can still be association if the Teacher doesn't own the Student's lifecycle.

### 4. Is Aggregation a type of Association?

Yes.

Aggregation is a specialized form of association representing a whole-part relationship.

Composition is also a specialized form of association, with stronger lifecycle ownership.

### 5. Is every method parameter automatically a UML Dependency?

A method parameter is a common sign of dependency when the class uses the parameter's type to perform an operation. However, model the relationship based on the actual design intent; a method call alone does not establish ownership.

### 6. Does Java have separate keywords for these relationships?

No.

Java doesn't have keywords such as `aggregation`, `composition`, or `association`.

We implement these relationships through object references, constructors, methods, and lifecycle management.

---

# 11. Quick Revision – Golden Rules

| Relationship | Remember This |
|---|---|
| Dependency | USES / relies on |
| Association | COMMUNICATES with / has a relationship with |
| Aggregation | HAS / groups, but doesn't own lifecycle |
| Composition | OWNS lifecycle |
| Inheritance | IS-A |

### Easy examples to memorize

- Member uses Book as a method parameter: Dependency
- Teacher – Student: Association
- Department – Professor: Aggregation
- House – Room: Composition
- Car – Vehicle: Inheritance

---

# 12. Final Advice for LLD

When designing a project, don't start by randomly creating classes and connecting them.

Follow this approach:

1. Understand the requirements.
2. Identify the important entities.
3. Identify each class's responsibilities.
4. Identify relationships between classes.
5. Decide the ownership and lifecycle requirements.
6. Draw a UML class diagram.
7. Implement the design in Java.
8. Review whether the design follows SOLID principles.

**Most importantly:**

Don't choose Aggregation or Composition just because one object is passed through a constructor or created using `new`.

Always understand the business requirement first.

For Dependency, first ask whether one class merely needs another class to perform an operation. For Association, Aggregation, and Composition, examine the lasting relationship and ownership.

The key question for whole-part relationships is:

**Who is responsible for the lifecycle of this object?**

That question will help you distinguish Aggregation from Composition in LLD problems.

