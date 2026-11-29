public class Young {
    public static void main(String[] args) {
        long sum = 0;
        for (int i = 0; i < 10_000_000; i++) {
            String s = "item-" + i;      // dies right away
            sum += s.length();
        }
        System.out.println("done " + sum);
    }
}
