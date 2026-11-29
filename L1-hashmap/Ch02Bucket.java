/** 1:07 From key to bucket: hashCode -> spread -> index. */
public class Ch02Bucket {
    public static void main(String[] args) {
        int h = "apple".hashCode();
        int s = h ^ (h >>> 16);     // mix the high bits into the low bits
        int i = s & 15;             // 16 buckets -> keep the lowest 4 bits
        System.out.println("h = " + h);
        System.out.println("s = " + s);
        System.out.println("i = " + i);
        System.out.println("s % 16 = " + (s % 16) + "  (same as s & 15, because 16 is a power of two)");

        // Without the spread step, keys that differ only in high bits collide.
        System.out.println("65536 & 15 = " + (65536 & 15) + ", 131072 & 15 = " + (131072 & 15));
        System.out.println("with spread: " + (Peek.spread(65536) & 15) + ", " + (Peek.spread(131072) & 15));
    }
}
