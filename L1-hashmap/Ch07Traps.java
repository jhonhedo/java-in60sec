import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;

/** 5:24 Three traps: null keys, mutable keys (threads are shown in the video, not here). */
public class Ch07Traps {
    public static void main(String[] args) {
        HashMap<String, String> n = new HashMap<>();
        n.put(null, "x");
        System.out.println("null key: hash " + Peek.spread(null) + ", get(null) = " + n.get(null));

        HashMap<List<Integer>, String> m = new HashMap<>();
        List<Integer> key = new ArrayList<>(List.of(1));
        System.out.println("[1] hashCode " + key.hashCode() + " -> bucket " + (Peek.spread(key) & 15));
        m.put(key, "found");
        key.add(2);   // the key changes while it is inside the map
        System.out.println("[1, 2] hashCode " + key.hashCode() + " -> bucket " + (Peek.spread(key) & 15));
        System.out.println("get = " + m.get(key) + ", containsKey = " + m.containsKey(key) + ", size = " + m.size());
    }
}
