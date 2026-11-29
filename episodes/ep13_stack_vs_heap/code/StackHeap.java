public class StackHeap {
  record User(String name) {}
  static class U { String n; U(String n){this.n=n;} }
  public static void main(String[] a){ int x = 5; U u = new U("Om"); System.out.println("x=" + x + " u=" + u); }
}
