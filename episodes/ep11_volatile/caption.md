This loop should stop after 1 second. It ran forever. 🤯

One missing keyword 👇

🔸 Main sets running = false, but the worker thread never sees it
🔸 Without volatile, the JIT can read the flag once and reuse that value forever
🔸 Our real run: worker STILL RUNNING 5 s later (3 out of 3 runs)
🔸 Add volatile: every read goes to main memory, so the worker stops instantly

⚠️ volatile = visibility, NOT atomicity. count++ still needs AtomicInteger.

💬 Have you ever had a thread that just wouldn't stop?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real runs on JDK 21.)
🎙️ Voice: ElevenLabs

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #multithreading #concurrency #volatile #jvm #backenddeveloper #techreels #codingreels
