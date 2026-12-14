# UML Multiplicity — Simple Revision Guide for LLD (Java)

A simple, practical guide to understanding multiplicity in UML class diagrams, deciding multiplicities from requirements, and translating them into Java code.

---

## 1. What is multiplicity?

**Multiplicity tells us how many objects of one class can be connected to one object of another class.**

It answers questions such as:

- Can one Customer have many Orders?
- Can an Order exist without an OrderItem?
- Can an Employee have more than one Manager?
- Can a Person have no Passport, or only one?

A UML relationship line tells us that two classes are related. Multiplicity tells us **how many objects can take part in that relationship**.

### Example: Customer and Order

Business rules:

1. A Customer can place zero or many Orders.
2. Every Order belongs to exactly one Customer.

```text
Customer  1  ----------------  0..*  Order
```

Read it in both directions:

- One Customer can have zero or many Orders.
- Each Order is connected to exactly one Customer.

**Important:** The multiplicity written beside a class tells how many objects of that class can be associated with one object at the opposite end.

---

## 2. Common multiplicity symbols

| UML notation | Meaning | Simple example |
|---|---|---|
| `1` | Exactly one | Every Order has one Customer |
| `0..1` | Zero or one | An Employee may have one ParkingSpace |
| `*` | Zero or many | A Customer can have many Orders |
| `0..*` | Zero or many | Same as `*` |
| `1..*` | One or many | A Team has at least one Player |
| `2..5` | At least 2 and at most 5 | A Group has 2 to 5 Members |
| `3` | Exactly three | A fixed group has three reviewers |

Think of a multiplicity as:

```text
minimum .. maximum
```

Examples:

- `0..1`: minimum 0, maximum 1.
- `1..1` or `1`: minimum 1, maximum 1.
- `0..*`: minimum 0, no fixed maximum.
- `1..*`: minimum 1, no fixed maximum.
- `2..5`: minimum 2, maximum 5.

`*` means “many” with no specified upper limit. It does not mean literally infinite memory or unlimited capacity.

---

## 3. How to read multiplicity correctly

This is the most important rule:

> The number beside one class tells how many objects of that class can be linked to one object of the class at the other end.

Example:

```text
Customer  1  ----------------  0..*  Order
```

- Read `0..*` beside Order: one Customer can have zero or many Orders.
- Read `1` beside Customer: one Order has exactly one Customer.

Do not read only from left to right. Always read both ends.

### Another example: Department and Employee

```text
Department  1  ----------------  0..*  Employee
```

This model says:

- One Department can have zero or many Employees.
- Each Employee belongs to exactly one Department.

This is a business rule. A different system might allow an Employee to work in multiple Departments; then the multiplicity would be different.

---

## 4. The four common relationship shapes

### A. One-to-one

Example: Person and Passport.

Assumed business rules:

- A Person can have zero or one Passport.
- Each Passport belongs to exactly one Person.

```text
Person  1  ----------------  0..1  Passport
```

Possible Java representation:

```java
class Person {
    private Passport passport; // may be null
}

class Passport {
    private Person owner;
}
```

If every Person must have a Passport, the multiplicity at the Passport end would be `1` instead of `0..1`.

### B. One-to-many

Example: Customer and Order.

```text
Customer  1  ----------------  0..*  Order
```

Possible Java representation:

```java
import java.util.ArrayList;
import java.util.List;

class Customer {
    private final List<Order> orders = new ArrayList<>();

    public void addOrder(Order order) {
        orders.add(order);
    }
}

class Order {
    private final Customer customer;

    public Order(Customer customer) {
        this.customer = customer;
    }
}
```

A Customer stores a collection of Orders. Each Order stores one Customer reference.

### C. Many-to-one

This is the same relationship viewed from the other direction.

For example:

- Many Orders can belong to one Customer.
- Each Order belongs to one Customer.

The relationship is still the Customer–Order relationship. “One-to-many” and “many-to-one” describe the direction from which you read it.

### D. Many-to-many

Example: Student and Course.

Assumed business rules:

- A Student can enroll in zero or many Courses.
- A Course can have zero or many Students.

```text
Student  0..*  ----------------  0..*  Course
```

Possible Java representation:

```java
import java.util.HashSet;
import java.util.Set;

class Student {
    private final Set<Course> courses = new HashSet<>();
}

class Course {
    private final Set<Student> students = new HashSet<>();
}
```

In real applications, many-to-many relationships often need an additional class when the relationship itself has information.

For example, an Enrollment may store:

- enrollment date
- grade
- status
- semester

```java
import java.time.LocalDate;

class Enrollment {
    private Student student;
    private Course course;
    private LocalDate enrollmentDate;
    private String grade;
}
```

Now Enrollment represents the relationship between Student and Course.

---

## 5. Multiplicity and relationship type are different

Do not confuse these two ideas.

- **Relationship type** tells what kind of relationship exists: association, aggregation, composition, dependency, or inheritance.
- **Multiplicity** tells how many objects participate in that relationship.

For example:

```text
Department 1  ◇----------------  0..* Professor
```

This can represent aggregation:

- The hollow diamond indicates aggregation.
- The numbers indicate how many Department and Professor objects are connected.

For composition:

```text
Order 1  ◆----------------  1..* OrderItem
```

- The filled diamond indicates composition.
- The numbers indicate one Order has one or more OrderItems, and each OrderItem belongs to one Order.

**Changing multiplicity does not automatically change aggregation into composition or association into inheritance.** They answer different questions.

---

## 6. How multiplicity helps when writing Java

Multiplicity often suggests the kind of field a class needs.

| UML multiplicity | Common Java representation |
|---|---|
| `1` | One object reference |
| `0..1` | Optional/nullable object reference |
| `0..*` | Collection such as `List<T>` or `Set<T>` |
| `1..*` | Collection that must contain at least one element |
| `2..5` | Collection with validation enforcing 2–5 elements |

Examples:

```java
class Order {
    private Customer customer;       // exactly one, if enforced
    private DiscountCoupon coupon;    // zero or one
    private List<OrderItem> items;    // zero or many, unless validated
}
```

### Important Java note

Java types do not automatically enforce UML multiplicity.

For example:

```java
private List<OrderItem> items = new ArrayList<>();
```

This list can be empty. If the UML says `1..*`, your code must enforce the minimum of one.

```java
public Order(List<OrderItem> items) {
    if (items == null || items.isEmpty()) {
        throw new IllegalArgumentException(
            "An order must contain at least one item"
        );
    }

    this.items = new ArrayList<>(items);
}
```

Likewise, a normal Java reference can be `null`, even if the UML says `1`. You must enforce required references through constructors, validation, or other appropriate design choices.

---

## 7. Full Java example: Customer, Order, and OrderItem

Business rules:

1. A Customer can have zero or many Orders.
2. Each Order belongs to exactly one Customer.
3. Each Order must have at least one OrderItem.
4. Each OrderItem belongs to exactly one Order.

Conceptual UML:

```text
Customer  1  ----------------  0..*  Order
Order     1  ◆---------------  1..*  OrderItem
```

Java example:

```java
import java.util.ArrayList;
import java.util.List;

class Customer {
    private final String name;
    private final List<Order> orders = new ArrayList<>();

    public Customer(String name) {
        this.name = name;
    }

    public void placeOrder(List<String> productNames) {
        if (productNames == null || productNames.isEmpty()) {
            throw new IllegalArgumentException(
                "An order must have at least one item"
            );
        }

        Order order = new Order(this, productNames);
        orders.add(order);
    }

    public List<Order> getOrders() {
        return List.copyOf(orders);
    }

    public String getName() {
        return name;
    }
}

class Order {
    private final Customer customer;
    private final List<OrderItem> items = new ArrayList<>();

    public Order(Customer customer, List<String> productNames) {
        if (customer == null) {
            throw new IllegalArgumentException("Customer is required");
        }
        if (productNames == null || productNames.isEmpty()) {
            throw new IllegalArgumentException("At least one item is required");
        }

        this.customer = customer;

        for (String productName : productNames) {
            items.add(new OrderItem(productName));
        }
    }

    public Customer getCustomer() {
        return customer;
    }

    public List<OrderItem> getItems() {
        return List.copyOf(items);
    }
}

class OrderItem {
    private final String productName;

    public OrderItem(String productName) {
        this.productName = productName;
    }

    public String getProductName() {
        return productName;
    }
}

public class Main {
    public static void main(String[] args) {
        Customer customer = new Customer("Asha");

        customer.placeOrder(List.of("Laptop", "Mouse"));
        customer.placeOrder(List.of("Keyboard"));

        System.out.println("Customer: " + customer.getName());
        System.out.println("Number of orders: "
                + customer.getOrders().size());

        for (Order order : customer.getOrders()) {
            System.out.println("Order item count: "
                    + order.getItems().size());
        }
    }
}
```

Possible output:

```text
Customer: Asha
Number of orders: 2
Order item count: 2
Order item count: 1
```

Notice how the code reflects the multiplicities:

- `Customer.orders` is a list because one Customer can have many Orders.
- `Order.customer` is one reference because every Order has one Customer.
- `Order.items` is a list because an Order has multiple OrderItems.
- The constructor validates `1..*` by rejecting an empty item list.

This example is intentionally small. A production design would also consider order IDs, prices, persistence, cancellation, and concurrency.

---

## 8. How to identify multiplicity from a problem statement

When solving an LLD problem, use this process:

### Step 1: Pick two related classes

Example: Library and Book.

### Step 2: Ask the question in both directions

- How many Books can one Library contain?
- How many Libraries can one Book belong to?

### Step 3: Identify the minimum

- Is zero allowed?
- Must there be at least one?

### Step 4: Identify the maximum

- Exactly one?
- At most one?
- Many?
- A fixed upper limit?

### Step 5: Write the multiplicity at both ends

Example, assuming a book belongs to one library in this model:

```text
Library  1  ◇----------------  0..*  Book
```

Interpretation:

- A Library can have zero or many Books.
- A Book belongs to exactly one Library.

If books can be shared across multiple libraries, the rule changes. Always use the actual requirements instead of memorizing a fixed answer.

---

## 9. Common mistakes to avoid

1. **Reading the number beside the wrong end.**  
   The number beside Order describes how many Orders can be linked to one Customer.

2. **Assuming every collection means `1..*`.**  
   A Java List can be empty. Use `0..*` unless the requirements require at least one.

3. **Assuming every relationship is one-to-many.**  
   Some are one-to-one or many-to-many.

4. **Assuming multiplicity determines the relationship type.**  
   It does not. Multiplicity and relationship type describe different things.

5. **Assuming Java automatically enforces UML multiplicity.**  
   Add validation where required.

6. **Guessing instead of reading requirements.**  
   The same pair of classes can have different multiplicities in different systems.

7. **Ignoring the relationship's business meaning.**  
   A Professor might work in one Department or several Departments depending on the organization's rules.

---

## 10. Quick revision sheet

| If the requirement says... | Think about... |
|---|---|
| Every A has exactly one B | `1` at the B end |
| An A may have one B or none | `0..1` at the B end |
| An A can have many Bs, or none | `0..*` at the B end |
| An A must have at least one B | `1..*` at the B end |
| An A can have 2 to 5 Bs | `2..5` at the B end |
| Both sides can have many objects | Many-to-many, often `0..*` at both ends |

### Five questions to ask every time

1. For one object of A, how many objects of B can be linked?
2. For one object of B, how many objects of A can be linked?
3. Is zero allowed?
4. Is there a minimum or maximum limit?
5. How will I enforce this rule in Java?

### One-line memory trick

**Multiplicity = minimum and maximum number of related objects.**

Relationship type tells you *what kind of connection* it is. Multiplicity tells you *how many objects* can participate.

---

## 11. Practice exercises

Try to write the multiplicity at both ends before checking the suggested answers.

### Exercise 1: School and Student

Assume:

- A School can have many Students.
- Every Student belongs to exactly one School.
- A School may temporarily have no Students.

Suggested multiplicity:

```text
School  1  ----------------  0..*  Student
```

### Exercise 2: Person and DrivingLicense

Assume:

- A Person may have zero or one DrivingLicense.
- Each DrivingLicense belongs to exactly one Person.

Suggested multiplicity:

```text
Person  1  ----------------  0..1  DrivingLicense
```

### Exercise 3: Student and Course

Assume:

- A Student may enroll in many Courses.
- A Course may have many Students.
- Either may exist before anyone enrolls.

Suggested multiplicity:

```text
Student  0..*  ----------------  0..*  Course
```

### Exercise 4: Team and Player

Assume:

- A Team must have at least one Player.
- Each Player belongs to exactly one Team.

Suggested multiplicity:

```text
Team  1  ----------------  1..*  Player
```

### Exercise 5: Order and OrderItem

Assume:

- Every Order must contain at least one OrderItem.
- Every OrderItem belongs to exactly one Order.

Suggested multiplicity:

```text
Order  1  ◆----------------  1..*  OrderItem
```

The filled diamond in this example represents composition, based on the assumption that OrderItems are owned parts of their Order. The multiplicity is a separate decision.

---

## Final takeaway

When drawing a UML class diagram:

1. Identify the classes.
2. Identify the relationship between each pair.
3. Decide the multiplicity by asking how many objects can be linked at each end.
4. Add the correct relationship notation (association, aggregation, composition, dependency, or inheritance).
5. Translate the diagram into Java fields, collections, and validation.

Practicing these steps will help you move from a problem statement to a UML diagram and then to Java code with much more confidence.
