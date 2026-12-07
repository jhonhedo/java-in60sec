In Java Spring Boot, @Controller and @RestController look almost the same. One returns a web page. The other returns JSON. 🤔

🔸 @Controller is the classic MVC controller. return "home" → Spring looks for a view template, like templates/home.html
🔸 Add @ResponseBody and the return value is written straight into the HTTP response body; Jackson turns your object into JSON
🔸 @RestController saves you that step. Real source (Spring Framework 6.2.1, RestController.java): it is itself annotated with @Controller and @ResponseBody. That's all it is.
🔸 Common bug: @Controller on an API → Spring tries to find a view instead of sending JSON

✅ Interview answer: @RestController = @Controller + @ResponseBody. @Controller for pages, @RestController for REST APIs.

💬 Have you hit the "looking for a view" bug?
📌 Save this for your next Spring Boot interview
➡️ Follow @java.in60sec for daily Spring Boot

#springboot #java #spring #javadeveloper #springframework #restapi #springmvc #backenddeveloper #javainterview #interviewprep #coding #softwareengineer #techreels #codingreels
