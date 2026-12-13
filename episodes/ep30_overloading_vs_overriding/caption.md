In Java, one object, two calls. One acted like a Dog, the other like an Animal. 🐶

🔸 Animal a = new Dog(); Dog overrides sound() → a.sound(): woof
🔸 Overriding is decided at RUNTIME, by the real object
🔸 Overloads describe(Animal) and describe(Dog) → describe(a): describe(Animal), not Dog
🔸 Overloading is decided at COMPILE TIME, by the declared type. javac only sees "Animal a"
🔸 Cast it: describe((Dog) a) → describe(Dog)

✅ Overriding follows the object. Overloading follows the variable type.

💬 Did you guess describe(Animal)?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #oops #polymorphism #overloading #overriding #javainterview #javainterviewquestions #coding #programming #learnjava #softwareengineer #techreels #codingreels
