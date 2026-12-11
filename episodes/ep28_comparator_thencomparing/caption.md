In Java, I added .reversed() to my comparator and it flipped the WRONG thing. Here's how sorting chains really work. 🔀

🔸 comparing(Emp::dept).thenComparing(Emp::salary, reverseOrder()) → dept first, then highest salary first:
   HR 70 Asha · HR 40 Meera · IT 90 Kiran · IT 50 Ravi
🔸 comparing(Emp::dept).thenComparing(Emp::salary).reversed() → .reversed() flips the WHOLE chain:
   IT 90 Kiran · IT 50 Ravi · HR 70 Asha · HR 40 Meera
🔸 Trap 2: a null dept → NullPointerException. Fix: comparing(Emp::dept, nullsLast(naturalOrder())) → Dev is last

✅ Reverse one key inside thenComparing, not the whole chain.

💬 Have you been bitten by .reversed()?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #comparator #sorting #java8 #javastreams #javainterview #coding #programming #learnjava #softwareengineer #backenddeveloper #techreels #codingreels
