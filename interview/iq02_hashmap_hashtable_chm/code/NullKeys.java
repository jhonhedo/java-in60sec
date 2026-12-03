import java.util.*;
import java.util.concurrent.*;
public class NullKeys {
    static void tryPut(String label, Map<String, Integer> m) {
        try { m.put(null, 1); System.out.println(label + ": ok, size = " + m.size()); }
        catch (Exception e) { System.out.println(label + ": " + e.getClass().getSimpleName()); }
    }
    public static void main(String[] args) {
        tryPut("HashMap", new HashMap<>());
        tryPut("Hashtable", new Hashtable<>());
        tryPut("ConcurrentHashMap", new ConcurrentHashMap<>());
    }
}
