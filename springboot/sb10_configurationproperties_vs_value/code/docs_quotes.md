Source: https://docs.spring.io/spring-boot/reference/features/external-config.html, section "@ConfigurationProperties vs. @Value" (fetched 2026-12-12)
| Feature | @ConfigurationProperties | @Value |
| Relaxed binding | Yes | Limited |
| Meta-data support | Yes | No |
| SpEL evaluation | No | Yes |
- "If you define a set of configuration keys for your own components, we recommend you group them in a POJO annotated with @ConfigurationProperties. Doing so will provide you with structured, type-safe object that you can inject into your own beans."
