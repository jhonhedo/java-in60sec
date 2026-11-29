import java.util.HashMap;

/** 3:42 Resizing: threshold = capacity x 0.75, then the table doubles. */
public class Ch05Resize {
    public static void main(String[] args) {
        HashMap<Integer, Integer> m = new HashMap<>();
        for (int i = 1; i <= 13; i++) {
            m.put(i, i);
            if (i >= 12) System.out.println(i + " entries: capacity " + Peek.capacity(m) + ", threshold " + Peek.threshold(m));
        }
        // On resize each node stays at its index or moves to index + old capacity. One bit decides: hash & 16.
        for (int k : new int[] {5, 21, 37}) {
            System.out.println(k + ": bucket " + (Peek.spread(k) & 15) + " in 16, bucket " + (Peek.spread(k) & 31)
                    + " in 32  (hash & 16 = " + (Peek.spread(k) & 16) + ")");
        }
        HashMap<String, Integer> big = HashMap.newHashMap(1000);   // Java 19+
        big.put("x", 1);
        System.out.println("newHashMap(1000): capacity " + Peek.capacity(big) + ", threshold " + Peek.threshold(big));
    }
}
