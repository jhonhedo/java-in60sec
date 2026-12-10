In Java, a lambda is NOT an anonymous class. Same code, same result, different class name. 👀

🔸 A functional interface has exactly ONE abstract method: Discount.apply(int price)
🔸 Anonymous class → javac writes a real file, Lam$1.class. getClass() prints: Lam$1
🔸 Lambda (price -> price - 10) → both return 90, but there's no extra class file. javap -p shows: private static int lambda$main$0(int)
🔸 At runtime the JVM builds a hidden class: Lam$$Lambda/0x00007fbcfc000400
🔸 @FunctionalInterface makes it a compile check. Add a second abstract method → javac: "Unexpected @FunctionalInterface annotation … multiple non-overriding abstract methods found in interface Discount"

✅ A lambda is a function for an interface with ONE abstract method, not a hidden anonymous class.

💬 Did you know lambdas don't create .class files?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real javac, javap and output, JDK 21.)

#java #javaprogramming #javadeveloper #lambda #functionalinterface #java8 #functionalprogramming #javainterview #coding #programming #learnjava #softwareengineer #backenddeveloper #techreels #codingreels
