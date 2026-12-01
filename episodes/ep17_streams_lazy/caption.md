Java streams: filter + map with print statements… and NOTHING prints. 🤯

Streams are lazy 👇

🔸 filter() and map() don't run anything. They just build a recipe
🔸 Work starts only at a terminal operation: findFirst(), collect(), forEach()
🔸 Then elements go through the pipeline ONE at a time
🔸 Real output: filter om → filter john → map john → result JOHN. "ravi" is never touched

✅ Intermediate ops are lazy. The terminal op runs the show.

💬 Did you know findFirst() can stop before reading the whole list?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real output, JDK 21.)

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #javastreams #streamapi #java8 #backenddeveloper #techreels #codingreels
