Java interview question: HashMap vs Hashtable vs ConcurrentHashMap. What's the difference? 🤔

🔸 HashMap: fast, NOT thread-safe, allows one null key
🔸 Hashtable: thread-safe, but locks the WHOLE map on every call. Legacy.
🔸 ConcurrentHashMap: thread-safe, locks only the bucket it writes to, reads never block
🔸 Bonus (real output): put(null, 1) → HashMap ok · Hashtable NullPointerException · ConcurrentHashMap NullPointerException

✅ Answer: one thread → HashMap. Many threads → ConcurrentHashMap.

💬 Have you ever been asked this in an interview?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for daily Java interview questions

(Real output, JDK 21.)

#java #javainterview #javainterviewquestions #javadeveloper #interviewprep #hashmap #concurrenthashmap #collections #multithreading #coding #programming #softwareengineer #backenddeveloper #techreels #codingreels
