import java.util.*;
import static java.util.Comparator.*;

public class Sort {
    record Emp(String name, String dept, int salary) {}
    public static void main(String[] args) {
        List<Emp> emps = List.of(new Emp("Ravi", "IT", 50), new Emp("Asha", "HR", 70),
                                 new Emp("Kiran", "IT", 90), new Emp("Meera", "HR", 40));
        List<Emp> a = new ArrayList<>(emps);
        a.sort(comparing(Emp::dept).thenComparing(Emp::salary, reverseOrder()));
        System.out.println("dept, then salary high-first:");
        a.forEach(e -> System.out.println("  " + e.dept() + " " + e.salary() + " " + e.name()));

        List<Emp> b = new ArrayList<>(emps);
        b.sort(comparing(Emp::dept).thenComparing(Emp::salary).reversed());
        System.out.println(".reversed() at the end:");
        b.forEach(e -> System.out.println("  " + e.dept() + " " + e.salary() + " " + e.name()));

        List<Emp> c = new ArrayList<>(emps); c.add(new Emp("Dev", null, 60));
        try { c.sort(comparing(Emp::dept)); } catch (NullPointerException ex) { System.out.println("null dept: NullPointerException"); }
        c.sort(comparing(Emp::dept, nullsLast(naturalOrder())));
        System.out.println("nullsLast: " + c.get(c.size() - 1).name() + " is last");
    }
}
