In Java, I added 3 items to my set and my counter said 6. Inheritance did that. 😬

🔸 CountingSet extends HashSet, overriding add() to count +1 and addAll() to count c.size()
🔸 s.addAll(List.of("a", "b", "c")) → real output: inheritance: added = 6
🔸 Why? HashSet's addAll calls add() for every item, a detail of the parent class you never wrote. Every item was counted twice
🔸 Composition fixes it: don't extend, keep a private Set field and forward calls to it → composition: added = 3

✅ Extend only for a true "is-a" relationship. To reuse code, wrap it instead.

💬 Have you been bitten by a parent class's hidden behaviour?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21, same in 3 runs.)

#java #javaprogramming #javadeveloper #oops #composition #inheritance #designprinciples #effectivejava #javainterview #coding #programming #softwareengineer #backenddeveloper #techreels #codingreels
