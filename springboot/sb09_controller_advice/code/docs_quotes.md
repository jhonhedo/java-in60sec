Source: https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-advice.html (fetched 2026-12-11)
- "@ExceptionHandler, @InitBinder, and @ModelAttribute methods apply only to the @Controller class, or class hierarchy, in which they are declared. If, instead, they are declared in an @ControllerAdvice or @RestControllerAdvice class, then they apply to any controller."
- "@RestControllerAdvice is a shortcut annotation that combines @ControllerAdvice with @ResponseBody, in effect simply an @ControllerAdvice whose exception handler methods render to the response body."
Source code: RestControllerAdvice.java (Spring Framework v6.2.1) lines 51-53: @ControllerAdvice / @ResponseBody / public @interface RestControllerAdvice
