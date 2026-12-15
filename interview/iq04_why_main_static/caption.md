Java interview question: why is main static? 🤔

🔸 The JVM calls main() before any object of your class exists
🔸 static means main() belongs to the class, so the JVM can call it without "new"
🔸 Remove static on Java 21: it compiles, but `java App` refuses to start: "Error: Main method is not static in class App, please define the main method as: public static void main(String[] args)"

✅ Answer: static lets the JVM start your program without creating an object.

💬 Did you know it still compiles without static?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for daily Java interview questions

(Real javac + java output, JDK 21.)

#java #javainterview #javainterviewquestions #javadeveloper #jvm #javabasics #interviewprep #coding #programming #learnjava #softwareengineer #backenddeveloper #techreels #codingreels
