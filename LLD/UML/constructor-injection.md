# Constructor Injection in Java

## 1. What is Constructor Injection?

Constructor Injection is a technique in which a class receives the objects it depends on through its constructor instead of creating those objects internally.

In simple words:

**Instead of a class creating its dependencies, we provide those dependencies from outside through its constructor.**

This is a form of Dependency Injection (DI).

---

## 2. Without Constructor Injection

Consider a `Member` class that needs a `Book` object.

```java
class Book {
    void display() {
        System.out.println("Book details");
    }
}

class Member {
    private Book book;

    Member() {
        this.book = new Book();
    }
}
```

### Problems

- Member creates the Book object internally.
- Member controls the creation of its dependency.
- It becomes harder to replace the Book implementation.
- It creates tighter coupling between Member and Book.

---

## 3. With Constructor Injection

Instead of creating the Book inside Member, we pass the Book object through the constructor.

```java
class Book {
    void display() {
        System.out.println("Book details");
    }
}

class Member {
    private Book book;

    Member(Book book) {
        this.book = book;
    }

    void borrowBook() {
        book.display();
    }
}
```

### Main Class

```java
public class Main {
    public static void main(String[] args) {

        Book book = new Book();

        Member member = new Member(book);

        member.borrowBook();
    }
}
```

### What happens?

1. We create the Book object outside the Member class.
2. We pass the Book object to the Member constructor.
3. The Member constructor receives the Book reference.
4. Member stores that reference in its instance variable.
5. Member can now use the Book object.

This is called **Constructor Injection**.

---

## 4. Visual Representation

```text
       Main Class
           |
           | Creates Book
           v
       Book Object
           |
           | Passes Book reference
           v
    Member Constructor
           |
           | Stores reference
           v
      Member Object
           |
           | Uses Book
           v
       Book Object
```

---

## 5. Advantages of Constructor Injection

### 1. Loose Coupling

A class does not need to create its dependencies internally.

### 2. Better Testability

We can pass mock or test objects instead of actual implementations.

### 3. Clear Dependencies

The constructor tells us exactly what objects a class needs.

### 4. Immutability

We can declare injected dependencies as `final` so their references cannot be reassigned.

```java
class Member {
    private final Book book;

    Member(Book book) {
        this.book = book;
    }
}
```

### 5. Better Maintainability

We can replace dependencies without changing the dependent class's object-creation logic.

---

## 6. Constructor Injection and Class Relationships

This is especially important in Low-Level Design (LLD).

**Constructor Injection is a way of providing dependencies. It does not automatically determine the UML relationship between two classes.**

The actual relationship depends on the business meaning and lifecycle ownership.

### Example 1: Association

A Member uses a Book temporarily.

```java
class Member {
    void borrowBook(Book book) {
        book.display();
    }
}
```

The Member interacts with the Book but does not own it.

Relationship: **Association** (a method parameter can also represent a dependency).

### Example 2: Aggregation

A Library contains independently existing Books.

```java
class Library {
    private List<Book> books;

    Library(List<Book> books) {
        this.books = books;
    }
}
```

The Library groups Books, but the Books can exist independently.

Relationship: **Aggregation**.

### Example 3: Composition

A House creates and controls its Rooms.

```java
class Room {
}

class House {
    private final List<Room> rooms = new ArrayList<>();

    House() {
        rooms.add(new Room());
        rooms.add(new Room());
    }
}
```

The House owns the Rooms as parts of its domain model.

Relationship: **Composition** (assuming Rooms are modeled as parts whose lifecycle is controlled by the House).

---

## 7. Constructor Injection vs Object Creation

| Without Injection | With Constructor Injection |
|---|---|
| Class creates its dependency | Dependency is provided externally |
| More tightly coupled | More loosely coupled |
| Harder to replace dependencies | Easier to replace dependencies |
| Harder to test independently | Easier to test |

---

## 8. Important Interview Points

1. Constructor Injection is a type of Dependency Injection.
2. Dependencies are passed through the constructor.
3. The dependent class does not create its dependency internally.
4. Constructor Injection improves testability and maintainability.
5. It makes dependencies explicit.
6. Constructor Injection does not automatically mean Aggregation or Composition.
7. The business relationship and lifecycle ownership determine the UML relationship.

---

## 9. Quick Revision

| Term | Meaning |
|---|---|
| Dependency Injection | Providing dependencies from outside |
| Constructor Injection | Providing dependencies through a constructor |
| Association | Objects communicate or maintain references to each other |
| Aggregation | Whole-part relationship with independent lifecycles |
| Composition | Whole-part relationship with lifecycle ownership |

### Remember

**Constructor Injection = How an object receives its dependency.**

**Association / Aggregation / Composition = What relationship exists between the objects.**

These are two different concepts in Low-Level Design.