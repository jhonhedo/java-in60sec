import java.util.HashMap;

/** 2:04 What put() really does: lazy table, threshold, return value. */
public class Ch03Put {
    public static void main(String[] args) {
        HashMap<String, Integer> m = new HashMap<>();
        System.out.println("table before put = " + (Peek.table(m) == null ? "null" : "array"));
        System.out.println("put first = " + m.put("apple", 1));
        System.out.println("length " + Peek.capacity(m) + ", threshold " + Peek.threshold(m));
        System.out.println("put again = " + m.put("apple", 2) + "  (the old value)");
        System.out.println("\"apple\" is in bucket " + (Peek.spread("apple") & 15));
    }
}
