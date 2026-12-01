import java.util.*;
import java.util.stream.*;
public class Reuse {
    public static void main(String[] args) {
        Stream<String> s = List.of("om", "john", "ravi").stream();
        System.out.println(s.count());
        System.out.println(s.count());
    }
}
