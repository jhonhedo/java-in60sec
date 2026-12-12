In Java, this method changed my object but couldn't replace it. If Java passed by reference, both would work. 🤯

🔸 Java ALWAYS passes by value
🔸 int: addInt(n) adds 10 to its copy → back in main: int after addInt: 5
🔸 Object: the value is the reference (a copy of the address). fill(cup) reaches the same Cup → cup after fill: 500
🔸 replace(cup) points its copy at new Cup(999) → main's variable never moves → cup after replace: 500
🔸 Strings aren't "by reference" either, they're immutable: s.concat("!") returns a new String → string after concat: hi

✅ Interview answer: Java passes a copy of the value. For objects, that value is a reference.

💬 Did you get this one right in your interview?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #passbyvalue #javabasics #javainterview #javainterviewquestions #coding #programming #learnjava #softwareengineer #backenddeveloper #techreels #codingreels
