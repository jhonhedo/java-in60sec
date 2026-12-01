Java interview question: can you override a static method? 🤔

Most people say YES. Real output says NO 👇

🔸 Parent p = new Child(); p.who() → prints "Parent", not "Child"
🔸 static methods belong to the class, so Java picks them by the REFERENCE type at compile time
🔸 That's method hiding, not overriding
🔸 Add @Override → javac: "static methods cannot be annotated with @Override"

✅ Answer: No. Static methods are hidden, never overridden.

💬 Did you get this right? Be honest 👇
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for daily Java interview questions

(Real output, JDK 21.)

#java #javainterview #javainterviewquestions #javadeveloper #interviewprep #coding #programming #learnjava #oop #softwareengineer #freshers #backenddeveloper #techreels #codingreels
