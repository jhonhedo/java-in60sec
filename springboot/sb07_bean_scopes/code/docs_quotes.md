Source: https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html (fetched 2026-12-09)
- Singleton: "Only one shared instance of a singleton bean is managed, and all requests for beans with an ID or IDs that match that bean definition result in that one specific bean instance being returned by the Spring container."
- Prototype: "The non-singleton prototype scope of bean deployment results in the creation of a new bean instance every time a request for that specific bean is made."
- "You cannot dependency-inject a prototype-scoped bean into your singleton bean, because that injection occurs only once, when the Spring container instantiates the singleton bean and resolves and injects its dependencies."
- "Spring does not manage the complete lifecycle of a prototype bean." ... "in the case of prototypes, configured destruction lifecycle callbacks are not called."
Source code: ConfigurableBeanFactory.java (Spring Framework v6.2.1) line 59 SCOPE_SINGLETON = "singleton"; line 66 SCOPE_PROTOTYPE = "prototype".
