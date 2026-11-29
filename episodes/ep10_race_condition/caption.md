2 sales. Total went up by 1. Where did the other sale go? 🤯

Your code has this bug too 👇

🔸 count++ looks like one step, but it's three: read, add, write
🔸 Two threads read the same value, so one write overwrites the other
🔸 We ran it 5 times: 173,191 · 200,000 · 164,344 · 140,219 · 156,329 (expected 200,000)
🔸 Once it was right by luck. That's why it slips past testing

✅ Fix: AtomicInteger, so read, add and write happen as one atomic step. 200,000 every time.

💬 Ever chased a bug that only shows up sometimes?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for Java in 60 seconds

(Real runs on JDK 21. Your numbers will differ.)
🎙️ Voice: ElevenLabs

#java #javaprogramming #javadeveloper #coding #programming #learnjava #javainterview #softwareengineer #multithreading #concurrency #racecondition #atomicinteger #backenddeveloper #techreels #codingreels
