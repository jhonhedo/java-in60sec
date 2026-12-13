Source: https://docs.spring.io/spring-boot/reference/actuator/endpoints.html (fetched 2026-12-13)
- "By default, only the health endpoint is exposed over HTTP and JMX. Since Endpoints may contain sensitive information, you should carefully consider when to expose them."
- "* can be used to select all endpoints." Example: management.endpoints.web.exposure.include=* / management.endpoints.web.exposure.exclude=env,beans
- "Before setting the management.endpoints.web.exposure.include, ensure that the exposed actuators do not contain sensitive information, are secured by placing them behind a firewall, or are secured by something like Spring Security."
- "by default, the health endpoint is mapped to /actuator/health." / "The default base path is /actuator."
