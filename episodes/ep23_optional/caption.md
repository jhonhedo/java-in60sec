In Java, this one line threw a NullPointerException. findUser returned null, and nobody checked. 😬

Optional: stop returning null 👇

🔸 Return Optional<User>, wrap with Optional.ofNullable(...)
🔸 Caller: findUser(9).map(User::name).orElse("guest") → guest. No exception.
🔸 Trap 1: orElse ALWAYS runs its argument. User found, but "fallback() called" still printed. orElseGet runs it only when empty.
🔸 Trap 2: Optional.of(null) → NullPointerException. Use ofNullable when the value can be null.

✅ Return Optional from methods, don't use it for fields, never call get() without checking.

💬 orElse or orElseGet: which one do you use?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #optional #nullpointerexception #java8 #backenddeveloper #techreels #codingreels
