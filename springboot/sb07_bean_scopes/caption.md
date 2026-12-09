In Java Spring Boot, every bean is a singleton by default. So what changes with prototype? 🤔

🔸 Singleton: one shared instance per container. Every injection returns the same object, so never keep request data in its fields
🔸 Prototype: @Scope("prototype") → a new instance every time the bean is requested
🔸 The trap: inject a prototype into a singleton and you get it only once. Spring docs: the injection "occurs only once, when the Spring container instantiates the singleton bean"
🔸 Fix: inject ObjectProvider<Cart> and call getObject() for a fresh one each time
🔸 Spring doesn't manage the full lifecycle of a prototype: destroy callbacks are never called, so you clean it up

✅ Interview answer: singleton = one shared instance, the default. Prototype = new instance per request, you clean it up.

💬 Have you hit the prototype-in-singleton trap?
📌 Save this for your next Spring Boot interview
➡️ Follow @java.in60sec for daily Spring Boot

#springboot #java #spring #javadeveloper #springframework #beanscope #singleton #prototype #dependencyinjection #backenddeveloper #javainterview #interviewprep #techreels #codingreels
