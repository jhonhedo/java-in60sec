public class Concat {
  public static void main(String[] a) {
    long t = System.nanoTime();
    String s = "";
    for (int i = 0; i < 50_000; i++) {
      s += i;
    }
    t = System.nanoTime() - t;
    System.out.println(t / 1_000_000 + " ms");
  }
}
