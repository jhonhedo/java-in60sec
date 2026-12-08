Source: https://docs.spring.io/spring-boot/reference/features/external-config.html (fetched 2026-12-08)
- "If you have configuration files with both .properties and YAML format in the same location, .properties takes precedence."
- "Spring Boot will also attempt to load profile-specific files using the naming convention application-{profile}."
- "Profile-specific properties are loaded from the same locations as standard application.properties, with profile-specific files always overriding the non-specific ones."
- Profiles are activated by the spring.profiles.active property.
