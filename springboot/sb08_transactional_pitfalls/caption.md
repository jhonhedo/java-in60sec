In Java Spring Boot, @Transactional can silently do NOTHING. 3 pitfalls interviewers love. 😬

🔸 Pitfall 1, self-invocation: transactions work through a proxy. Spring docs: "only external method calls coming in through the proxy are intercepted." placeOrder() calling this.save() in the same class → no transaction
🔸 Pitfall 2, checked exceptions: by default "Any RuntimeException or Error triggers rollback, and any checked Exception does not." Throw an IOException and the data is committed. Fix: @Transactional(rollbackFor = Exception.class)
🔸 Pitfall 3, private methods: a private method can't be overridden, so the proxy can't intercept it. Keep transactional methods public

✅ Interview answer: transactions are proxy-based. Call through the proxy, keep methods public, set rollbackFor when you throw checked exceptions.

💬 Which one has bitten you?
📌 Save this for your next Spring Boot interview
➡️ Follow @java.in60sec for daily Spring Boot

#springboot #java #spring #javadeveloper #springframework #transactional #transactions #springdatajpa #backenddeveloper #microservices #javainterview #interviewprep #techreels #codingreels
