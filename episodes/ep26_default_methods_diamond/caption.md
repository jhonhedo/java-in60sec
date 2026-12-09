In Java, this class doesn't compile. Two interfaces, one method name. Welcome to the diamond problem. 💎

🔸 Since Java 8, interfaces can have default methods. Flyer.move() → "fly", Swimmer.move() → "swim"
🔸 class Duck implements Flyer, Swimmer { } → javac: "types Flyer and Swimmer are incompatible; class Duck inherits unrelated defaults for move() from types Flyer and Swimmer"
🔸 Fix: override move() in Duck and pick explicitly: Flyer.super.move() + " and " + Swimmer.super.move() → output: fly and swim
🔸 Rule 2: a class always wins. Robot extends Machine implements Flyer → Machine's move() → output: roll, not fly

✅ Class beats interface. Two interfaces clash? You must override.

💬 Did you know about X.super.method()?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real javac error and output, JDK 21.)

#java #javaprogramming #javadeveloper #oops #interface #defaultmethods #diamondproblem #java8 #javainterview #coding #programming #softwareengineer #backenddeveloper #techreels #codingreels
