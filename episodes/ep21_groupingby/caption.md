In Java, this SQL query takes one line. So does this stream. 🤯

groupingBy = GROUP BY for streams 👇

🔸 groupingBy(Emp::dept, counting()) → {Sales=2, HR=1, IT=2}
🔸 Swap the second collector: mapping(Emp::name, toList()) → {Sales=[sam, ana], HR=[ravi], IT=[om, john]}
🔸 Need sorted keys? Pass TreeMap::new → {HR=50.0, IT=85.0, Sales=65.0} (average salary)
🔸 Default is a HashMap, so the order is NOT guaranteed

✅ groupingBy(key, downstream collector) is GROUP BY in one line.

💬 What's your most-used collector?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #javastreams #collectors #groupingby #sql #backenddeveloper #techreels #codingreels
