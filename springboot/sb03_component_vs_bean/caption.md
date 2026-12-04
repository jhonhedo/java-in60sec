In Java Spring Boot, @Component and @Bean both create beans. So when do you use which? 🤔

🔸 @Component goes on YOUR class. Component scanning finds it at startup and creates one instance (singleton)
🔸 @Service, @Repository and @Controller are all @Component under the hood
🔸 @Bean goes on a method inside a @Configuration class. You write the creation code; Spring registers what you return
🔸 Use @Bean for classes you can't annotate (ObjectMapper, a third-party client) or when creation needs custom logic
🔸 Real source (Spring Framework 6.2.1): Component.java → @Target(ElementType.TYPE) · Bean.java → @Target({ElementType.METHOD, ...})

✅ Interview answer: @Component = auto-detected on your own class. @Bean = declared on a method, for code you don't own.

💬 Which one do you use more?
📌 Save this for your next Spring Boot interview
➡️ Follow @java.in60sec for daily Spring Boot

#springboot #java #spring #javadeveloper #springframework #backenddeveloper #microservices #javainterview #interviewprep #coding #programming #softwareengineer #techreels #codingreels
