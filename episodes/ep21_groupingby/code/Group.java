import java.util.*;
import java.util.stream.*;
public class Group {
    record Emp(String name, String dept, int salary) {}
    public static void main(String[] args) {
        List<Emp> emps = List.of(
            new Emp("om", "IT", 90), new Emp("john", "IT", 80),
            new Emp("ravi", "HR", 50), new Emp("sam", "Sales", 60), new Emp("ana", "Sales", 70));
        Map<String, Long> count = emps.stream()
            .collect(Collectors.groupingBy(Emp::dept, Collectors.counting()));
        System.out.println(count);
        Map<String, List<String>> names = emps.stream()
            .collect(Collectors.groupingBy(Emp::dept, Collectors.mapping(Emp::name, Collectors.toList())));
        System.out.println(names);
        Map<String, Double> avg = emps.stream()
            .collect(Collectors.groupingBy(Emp::dept, TreeMap::new, Collectors.averagingInt(Emp::salary)));
        System.out.println(avg);
    }
}
