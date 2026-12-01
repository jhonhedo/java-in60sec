import java.util.*;
import java.util.stream.*;
public class Lazy {
    public static void main(String[] args) {
        List<String> names = List.of("om", "john", "ravi");
        Stream<String> s = names.stream()
            .filter(n -> { System.out.println("filter " + n); return n.length() > 2; })
            .map(n -> { System.out.println("map " + n); return n.toUpperCase(); });
        System.out.println("--- nothing ran yet ---");
        String first = s.findFirst().get();
        System.out.println("result " + first);
    }
}
