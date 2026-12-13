# The Factory Pattern Story

### From One Chat Service to Simple Factory, Registry & Abstract Factory

> **LLD Trainer Tutorial** · Java + Python
>
> Understand **Dependency Inversion**, **Simple Factory**, **Registry-based Factory**, the **Open/Closed Principle**, and **Abstract Factory** by living through the problems that created them.

---

# Chapter 1 — Day One: "Just Use OpenAI"

> 📅 **Monday morning.** Rahul drops by Priya's desk.
>
> **Rahul:** "We're launching AskBot next week. Build a `ChatService` that sends the user's question to OpenAI and returns the answer. Keep it simple."
>
> Priya writes the most natural code possible.

[Chapter 1: ChatService creates OpenAIClient directly](#chapter-1--day-one-just-use-openai)

### Java

```java
class OpenAIClient {

    public String chat(String prompt) {
        return "Response from OpenAI";
    }
}

class ChatService {

    private OpenAIClient client;

    public ChatService() {
        client = new OpenAIClient();   // ChatService builds its own client
    }

    public String chat(String prompt) {
        return client.chat(prompt);
    }
}

public class Main {

    public static void main(String[] args) {
        ChatService service = new ChatService();
        System.out.println(service.chat("Explain Factory Pattern"));
    }
}
```python

### Python

```python
class OpenAIClient:

    def chat(self, prompt):
        return "Response from OpenAI"

class ChatService:

    def __init__(self):
        self.client = OpenAIClient()   # ChatService builds its own client

    def chat(self, prompt):
        return self.client.chat(prompt)

service = ChatService()
print(service.chat("Explain Factory Pattern"))
```java

> ✅ **Is anything wrong here?** Not yet. When the requirement is "we only use OpenAI", this code is fine. Good design isn't about predicting every future. It's about reacting well when the future arrives.

**Now look closely at one detail:** the arrow says `new OpenAIClient()`. `ChatService` doesn't just *use* OpenAI. It **builds** OpenAI itself. Remember this, because it's about to hurt.

---

# Chapter 2 — One Month Later: "We're Switching to Anthropic"

> 📅 **A month later.** A Slack message pops up.
>
> **Rahul:** "Finance compared prices. We're moving from OpenAI to Anthropic. Can you switch it today?"
>
> Priya opens `ChatService`, the heart of the product, and starts editing.

```java
class ChatService {

    private AnthropicClient client;         // changed

    public ChatService() {
        client = new AnthropicClient();     // changed
    }
}
```java

[Chapter 2: switching vendor forces edits to ChatService](#chapter-2--one-month-later-were-switching-to-anthropic)

### 🚨 The first design smell

Ask yourself: **why did a pricing decision force Priya to edit the core business class?**

Because the **high-level** class (`ChatService`, which holds the business logic) knows the exact name of a **low-level** detail (`OpenAIClient`, a vendor SDK wrapper).

> 🔌 **Analogy: the wall socket.** Your laptop charger plugs into a wall socket. It doesn't care whether the power comes from a coal plant, a solar farm, or a dam. If you had to **rewire your laptop** every time the city changed power plants, that would be absurd.
>
> Right now, `ChatService` is a laptop that has been **soldered directly to one power plant**.

---

# Chapter 3 — The Fix: Dependency Inversion

Priya asks the key question:

> **"Why should `ChatService` care whether the provider is OpenAI or Anthropic?"**

It shouldn't. All it needs is *something that can chat*. So she defines that "something" as a contract, the **socket**.

[Chapter 3: ChatService depends on the LLMClient interface](#chapter-3--the-fix-dependency-inversion)

> 🔁 **Why is it called "inversion"?** Look at the arrows. Before, `ChatService` pointed **down** at `OpenAIClient`. Now **both** point **toward the interface in the middle**. The vendor classes now depend on a contract that the business side owns. The dependency direction has been flipped.

### Java

```java
interface LLMClient {
    String chat(String prompt);
}

class OpenAIClient implements LLMClient {
    @Override
    public String chat(String prompt) {
        return "Response from OpenAI";
    }
}

class AnthropicClient implements LLMClient {
    @Override
    public String chat(String prompt) {
        return "Response from Anthropic";
    }
}

class ChatService {

    private final LLMClient client;

    public ChatService(LLMClient client) {   // the client is handed in from outside
        this.client = client;
    }

    public String chat(String prompt) {
        return client.chat(prompt);
    }
}
```java

Usage. Swap providers **without touching `ChatService`**:

```python
ChatService service = new ChatService(new OpenAIClient());
System.out.println(service.chat("Explain Factory Pattern"));

ChatService service2 = new ChatService(new AnthropicClient());   // ChatService unchanged
```python

### Python

Python doesn't need a formal interface, but an abstract base class states the contract clearly.

```python
from abc import ABC, abstractmethod

class LLMClient(ABC):

    @abstractmethod
    def chat(self, prompt):
        pass

class OpenAIClient(LLMClient):

    def chat(self, prompt):
        return "Response from OpenAI"

class AnthropicClient(LLMClient):

    def chat(self, prompt):
        return "Response from Anthropic"

class ChatService:

    def __init__(self, client: LLMClient):
        self.client = client

    def chat(self, prompt):
        return self.client.chat(prompt)

service = ChatService(OpenAIClient())
print(service.chat("Explain Factory Pattern"))

service = ChatService(AnthropicClient())   # ChatService unchanged
```java

### 📌 What did we just learn? Two ideas, not one

| **Idea**                                 | **Meaning in this story**                                                           |
| ---------------------------------------- | ----------------------------------------------------------------------------------- |
| **Dependency Inversion Principle (DIP)** | `ChatService` depends on the `LLMClient` **abstraction**, not on a concrete vendor. |
| **Dependency Injection (DI)**            | The client is **handed in** through the constructor instead of being built inside.  |

> 😌 **Priya's relief:** next time Rahul changes vendors, `ChatService` doesn't change at all.

---

# Chapter 4 — Three Providers, and `if/else` Starts Spreading

> 📅 **A few months later.**
>
> **Rahul:** "Big enterprise customers want a choice. Support **OpenAI, Anthropic, and Gemini**. The customer's config file decides which one."
>
> The provider is now a **string** that arrives at runtime, like `"openai"`. Someone has to turn that string into an object. Priya takes the quickest route and puts it inside `ChatService`.

### Java

```java
class ChatService {

    private LLMClient client;

    public ChatService(String provider) {
        if (provider.equals("openai")) {
            client = new OpenAIClient();
        } else if (provider.equals("anthropic")) {
            client = new AnthropicClient();
        } else if (provider.equals("gemini")) {
            client = new GeminiClient();
        }
    }

    public String chat(String prompt) {
        return client.chat(prompt);
    }
}
```python

### Python

```python
class ChatService:

    def __init__(self, provider):
        if provider == "openai":
            self.client = OpenAIClient()
        elif provider == "anthropic":
            self.client = AnthropicClient()
        elif provider == "gemini":
            self.client = GeminiClient()

    def chat(self, prompt):
        return self.client.chat(prompt)
```java

### 🚨 Now zoom out to the whole company

AskBot grows. The **SummaryService**, **TranslationService**, **SupportBotService**, and eventually around 100 services all need an LLM. And every team copies the same `if/else`.

![Chapter 4: every service copies the same if/else](images/chapter-4.png)

> **Image note:** The uploaded Markdown ended before the embedded image data was complete. The PNG in `images/` is the recoverable portion of that original image; replace it with the full original diagram if you have it.
