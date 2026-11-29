import java.lang.reflect.*;
import java.util.*;
import java.util.concurrent.*;

/** Real proof of what Ep 7 shows: who blocks whom while one thread holds a write in bucket 11 for 600 ms. */
public class VerifyLocks {
    static long ms(long t0) { return (System.nanoTime() - t0) / 1_000_000; }

    static void run(String name, Map<String, Integer> m) throws Exception {
        m.put("fig", 0); m.put("grape", 0);               // nodes already in buckets 5 and 11
        ExecutorService ex = Executors.newFixedThreadPool(4);
        CountDownLatch holding = new CountDownLatch(1);
        // T2 writes "tomato" into bucket 11 and holds the write for 600 ms
        ex.submit(() -> m.compute("tomato", (k, v) -> { holding.countDown(); sleep(600); return 2; }));
        holding.await();
        long t0 = System.nanoTime();
        Future<Long> t1 = ex.submit(() -> { m.put("olive", 1); return ms(t0); });     // different bucket (5)
        Future<Long> t3 = ex.submit(() -> { m.put("tulip", 3); return ms(t0); });     // same bucket (11)
        Future<Long> rd = ex.submit(() -> { m.get("grape"); return ms(t0); });        // read of bucket 11
        System.out.printf("%-26s T1 put(olive)->bucket 5: %4d ms | T3 put(tulip)->bucket 11: %4d ms | get(grape): %4d ms%n",
            name, t1.get(), t3.get(), rd.get());
        ex.shutdown();
    }
    static void sleep(long t) { try { Thread.sleep(t); } catch (InterruptedException e) { throw new RuntimeException(e); } }

    public static void main(String[] a) throws Exception {
        for (String k : new String[]{"fig", "olive", "grape", "tomato", "tulip"}) {
            int h = k.hashCode(); int spread = (h ^ (h >>> 16)) & 0x7fffffff;  // ConcurrentHashMap.spread()
            System.out.printf("%-7s hashCode=%-11d index=%d%n", k, h, spread & 15);
        }
        run("Collections.synchronizedMap", Collections.synchronizedMap(new HashMap<>()));
        run("ConcurrentHashMap", new ConcurrentHashMap<>());
        // confirm the real CHM table layout
        ConcurrentHashMap<String, Integer> c = new ConcurrentHashMap<>();
        for (String k : new String[]{"fig", "olive", "grape", "tomato", "tulip"}) c.put(k, 0);
        Field tf = ConcurrentHashMap.class.getDeclaredField("table"); tf.setAccessible(true);
        Object[] tab = (Object[]) tf.get(c);
        Class<?> node = Class.forName("java.util.concurrent.ConcurrentHashMap$Node");
        Field kf = node.getDeclaredField("key"), nf = node.getDeclaredField("next"); kf.setAccessible(true); nf.setAccessible(true);
        for (int i = 0; i < tab.length; i++) if (tab[i] != null) {
            StringBuilder sb = new StringBuilder("CHM bucket " + i + ": ");
            for (Object n = tab[i]; n != null; n = nf.get(n)) sb.append(kf.get(n)).append(" -> ");
            System.out.println(sb.append("null"));
        }
    }
}
