Java interview question: final vs finally vs finalize. Three words, three different things. 🤔

🔸 final = keyword. Variable can't be reassigned, method can't be overridden, class can't be extended
🔸 finally = block. It always runs after try, even after a return (real output: "finally runs, even after return", then result = 1)
🔸 finalize() = method the GC might call. Deprecated and marked for removal (javac: "[removal] finalize() in Object has been deprecated and marked for removal")
🔸 Instead of finalize: try-with-resources or Cleaner

✅ Answer: keyword, block, dead method.

💬 Which one did you mix up first?
📌 Save this for your next Java interview
➡️ Follow @java.in60sec for daily Java interview questions

(Real output, JDK 21.)

#java #javainterview #javainterviewquestions #javadeveloper #interviewprep #final #finally #finalize #exceptions #coding #programming #softwareengineer #backenddeveloper #techreels #codingreels
