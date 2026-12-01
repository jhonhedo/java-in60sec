import java.util.*;
import java.util.stream.*;
public class SideEffect {
    public static void main(String[] args) {
        List<Integer> out = new ArrayList<>();
        try {
            IntStream.range(0, 100_000).parallel().forEach(out::add);
            System.out.println("forEach + add: size = " + out.size());
        } catch (Exception e) {
            System.out.println("forEach + add: " + e);
        }
        List<Integer> good = IntStream.range(0, 100_000).parallel().boxed().toList();
        System.out.println("toList(): size = " + good.size());
    }
}
