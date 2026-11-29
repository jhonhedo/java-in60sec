import java.lang.reflect.Field;
import java.util.HashMap;

/** Reads HashMap's private fields so the demos can show what happens inside.
 *  Needs: java --add-opens java.base/java.util=ALL-UNNAMED ... */
final class Peek {
    /** The same "spread" step HashMap.hash() does: h ^ (h >>> 16). */
    static int spread(Object key) {
        int h;
        return (key == null) ? 0 : (h = key.hashCode()) ^ (h >>> 16);
    }
    static Object[] table(HashMap<?, ?> m) { return (Object[]) get(m, "table"); }
    static int capacity(HashMap<?, ?> m) { Object[] t = table(m); return t == null ? 0 : t.length; }
    static int threshold(HashMap<?, ?> m) { return (int) get(m, "threshold"); }
    /** "Node" for a plain chain, "TreeNode" once the bucket is a red-black tree. */
    static String bucketType(HashMap<?, ?> m, Object key) {
        Object[] t = table(m);
        return t[(t.length - 1) & spread(key)].getClass().getSimpleName();
    }
    private static Object get(HashMap<?, ?> m, String name) {
        try {
            Field f = HashMap.class.getDeclaredField(name);
            f.setAccessible(true);
            return f.get(m);
        } catch (ReflectiveOperationException e) {
            throw new IllegalStateException("Run with --add-opens java.base/java.util=ALL-UNNAMED", e);
        }
    }
}
