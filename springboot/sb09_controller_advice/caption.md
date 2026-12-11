In Java Spring Boot, try-catch in every controller? There's a better way: @ControllerAdvice. 🛡️

🔸 An @ExceptionHandler inside a controller only handles that controller
🔸 Spring docs: if they are declared in an @ControllerAdvice or @RestControllerAdvice class, "then they apply to any controller"
🔸 Write ONE class: @RestControllerAdvice + @ExceptionHandler(UserNotFoundException.class) → ResponseEntity.status(404).body(...). Every controller now just throws
🔸 Real source (Spring Framework 6.2.1, RestControllerAdvice.java): @ControllerAdvice + @ResponseBody, the same trick as @RestController

✅ Interview answer: @ExceptionHandler handles the error, @ControllerAdvice makes it global, @RestControllerAdvice returns JSON.

💬 How do you return errors in your APIs?
📌 Save this for your next Spring Boot interview
➡️ Follow @java.in60sec for daily Spring Boot

#springboot #java #spring #javadeveloper #springframework #exceptionhandling #restapi #controlleradvice #backenddeveloper #microservices #javainterview #interviewprep #techreels #codingreels
