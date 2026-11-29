import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;

/** 4:29 Treeify: a long chain becomes a red-black tree, but only from 64 buckets. */
public class Ch06Treeify {
    public static void main(String[] args) {
        // "Aa" and "BB" have the same hashCode, so any string built from those blocks collides too.
        List<String> keys = new ArrayList<>(List.of("Aa", "BB"));
        while (keys.size() < 16) {
            List<String> next = new ArrayList<>();
            for (String k : keys) { next.add(k + "Aa"); next.add(k + "BB"); }
            keys = next;
        }
        System.out.println(keys.size() + " keys like " + keys.subList(0, 3) + ", all hashCode " + keys.get(0).hashCode());

        HashMap<String, Integer> m = new HashMap<>();
        for (int i = 0; i < 9; i++) {
            m.put(keys.get(i), i);
            if (i >= 7) System.out.println((i + 1) + " keys: capacity " + Peek.capacity(m) + ", bucket is a " + Peek.bucketType(m, keys.get(0)));
        }
        HashMap<String, Integer> t = new HashMap<>(64);
        for (int i = 0; i < 9; i++) t.put(keys.get(i), i);
        System.out.println("capacity 64, 9 keys: bucket is a " + Peek.bucketType(t, keys.get(0)));
    }
}
