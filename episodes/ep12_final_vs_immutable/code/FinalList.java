import java.util.*;
public class FinalList {
    public static void main(String[] args) {
        final List<String> names = new ArrayList<>();
        names.add("Om");
        names.add("John");
        System.out.println(names);
        List<String> fixed = List.of("Om", "John");
        try { fixed.add("Ravi"); }
        catch (Exception e) { System.out.println(e); }
    }
}
