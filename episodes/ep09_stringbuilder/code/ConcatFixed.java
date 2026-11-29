public class Concat {
  public static void main(String[] a) {
    long t = System.nanoTime();
    StringBuilder sb = new StringBuilder();
    for (int i = 0; i < 50_000; i++) {
      sb.append(i);
    }
    String s = sb.toString();
    t = System.nanoTime() - t;
    System.out.println(t / 1_000_000 + " ms");
  }
}
