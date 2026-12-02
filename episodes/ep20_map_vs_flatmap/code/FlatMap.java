import java.util.*;
public class FlatMap {
    public static void main(String[] args) {
        List<List<String>> teams = List.of(List.of("om", "john"), List.of("ravi", "sam"));
        var a = teams.stream().map(t -> t).toList();
        System.out.println("map:     " + a + "  size = " + a.size());
        var b = teams.stream().flatMap(List::stream).toList();
        System.out.println("flatMap: " + b + "  size = " + b.size());
        var c = teams.stream().map(List::stream).toList();
        System.out.println("map(List::stream) element: " + c.get(0).getClass().getSimpleName());
    }
}
