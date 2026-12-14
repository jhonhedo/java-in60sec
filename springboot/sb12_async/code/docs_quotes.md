Source: https://docs.spring.io/spring-framework/reference/integration/scheduling.html (fetched 2026-12-14)
- "You can provide the @Async annotation on a method so that invocation of that method occurs asynchronously. In other words, the caller returns immediately upon invocation, while the actual execution of the method occurs in a task that has been submitted to a Spring TaskExecutor."
- "To enable support for @Scheduled and @Async annotations, you can add @EnableScheduling and @EnableAsync to one of your @Configuration classes"
- "In the simplest case, you can apply the annotation to a method that returns void." / "such methods are required to have a Future-typed return value." / CompletableFuture also allowed.
- "The default advice mode for processing @Async annotations is proxy which allows for interception of calls through the proxy only. Local calls within the same class cannot get intercepted that way."
