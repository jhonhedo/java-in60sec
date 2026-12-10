Sources (fetched 2026-12-10):
https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html
- "In proxy mode (which is the default), only external method calls coming in through the proxy are intercepted. This means that self-invocation (in effect, a method within the target object calling another method of the target object) does not lead to an actual transaction at runtime even if the invoked method is marked with @Transactional."
- "The @Transactional annotation is typically used on methods with public visibility. As of 6.0, protected or package-visible methods can also be made transactional for class-based proxies by default."
- Default settings: "Any RuntimeException or Error triggers rollback, and any checked Exception does not."
https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html
- "Checked exceptions that are thrown from a transactional method do not result in a rollback in the default configuration."
- "When using @Transactional, rollback rules may be configured via the rollbackFor/noRollbackFor ... attributes"
