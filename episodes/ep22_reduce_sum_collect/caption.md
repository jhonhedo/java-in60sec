In Java, the same reduce gave me 25… and then 65. Only one word changed: parallel. 🤯

reduce vs sum vs collect 👇

🔸 reduce(0, Integer::sum), mapToInt().sum() and collect(summingInt(...)) all give 15
🔸 For plain numbers, mapToInt().sum() is the cleanest, and it avoids boxing
🔸 The trap: reduce(10, Integer::sum) → sequential 25, parallel 65 (3 of 3 runs)
🔸 Why? In parallel, every chunk starts from the identity again
🔸 The identity must change nothing: 0 for sum, 1 for multiply

✅ sum for numbers, collect for collections, reduce only with a true identity.

💬 Have you ever used reduce with a non-zero start?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #javastreams #reduce #parallelstreams #backenddeveloper #techreels #codingreels
