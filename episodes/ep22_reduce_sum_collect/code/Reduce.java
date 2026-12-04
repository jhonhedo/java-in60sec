import java.util.*;
import java.util.stream.*;
public class Reduce {
    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5);
        System.out.println("reduce:  " + nums.stream().reduce(0, Integer::sum));
        System.out.println("sum:     " + nums.stream().mapToInt(Integer::intValue).sum());
        System.out.println("collect: " + nums.stream().collect(Collectors.summingInt(Integer::intValue)));
        System.out.println("identity 10, sequential: " + nums.stream().reduce(10, Integer::sum));
        System.out.println("identity 10, parallel:   " + nums.parallelStream().reduce(10, Integer::sum));
    }
}
