Java Encapsulation: your field is public, and anyone can set the balance to -1,000,000. I just did. 💸

🔸 public field = an open cash box. open.balance = -1_000_000 from outside → real output: balance = -1000000. No check, no error
🔸 private field = a locked safe. The same line doesn't even compile → javac: "balance has private access in Account"
🔸 Methods = the ATM in front of the safe. withdraw(30) → balance = 70. withdraw(1_000_000) → rejected: invalid amount. Balance stays 70
🔸 Encapsulation = hide the data, expose behaviour, validate every change

✅ Fields private, methods decide what's allowed.

💬 Still writing public fields anywhere?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output and javac error, JDK 21.)

#java #javaprogramming #javadeveloper #oops #encapsulation #javabasics #javainterview #javainterviewquestions #coding #programming #learnjava #softwareengineer #backenddeveloper #techreels #codingreels
