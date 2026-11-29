import java.util.HashMap;

/** 2:46 Collisions: same hash, same bucket, equals() picks the key. */
public class Ch04Collide {
    public static void main(String[] args) {
        HashMap<String, Integer> m = new HashMap<>();
        m.put("Aa", 1);
        m.put("BB", 2);
        System.out.println("Aa index = " + (Peek.spread("Aa") & 15) + ", BB index = " + (Peek.spread("BB") & 15));
        System.out.println("get(Aa) = " + m.get("Aa") + ", get(BB) = " + m.get("BB"));
    }
}
