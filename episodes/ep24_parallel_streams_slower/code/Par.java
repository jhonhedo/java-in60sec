import java.util.*;
import java.util.function.*;
import java.util.stream.*;

public class Par {
    static long median(LongSupplier work) {
        for (int i = 0; i < 30; i++) work.getAsLong();          // warm up the JIT
        long[] t = new long[21];
        for (int i = 0; i < t.length; i++) {
            long s = System.nanoTime(); work.getAsLong(); t[i] = System.nanoTime() - s;
        }
        Arrays.sort(t); return t[t.length / 2] / 1_000;          // microseconds
    }
    public static void main(String[] a) {
        List<Integer> small = IntStream.rangeClosed(1, 1_000).boxed().toList();
        System.out.println("cores: " + Runtime.getRuntime().availableProcessors());
        System.out.println("1,000 items   sequential: " + median(() -> small.stream().mapToLong(x -> x).sum()) + " us");
        System.out.println("1,000 items   parallel:   " + median(() -> small.parallelStream().mapToLong(x -> x).sum()) + " us");
        System.out.println("iterate 1M    sequential: " + median(() -> Stream.iterate(1L, x -> x + 1).limit(1_000_000).mapToLong(x -> x).sum()) + " us");
        System.out.println("iterate 1M    parallel:   " + median(() -> Stream.iterate(1L, x -> x + 1).limit(1_000_000).parallel().mapToLong(x -> x).sum()) + " us");
        System.out.println("range 20M     sequential: " + median(() -> LongStream.rangeClosed(1, 20_000_000).map(x -> x * x % 7).sum()) + " us");
        System.out.println("range 20M     parallel:   " + median(() -> LongStream.rangeClosed(1, 20_000_000).parallel().map(x -> x * x % 7).sum()) + " us");
    }
}
