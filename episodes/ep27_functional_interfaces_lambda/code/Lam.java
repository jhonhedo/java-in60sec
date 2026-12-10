@FunctionalInterface
interface Discount { int apply(int price); }

public class Lam {
    public static void main(String[] args) {
        Discount anon = new Discount() {                  // anonymous class
            public int apply(int price) { return price - 10; }
        };
        Discount lambda = price -> price - 10;            // lambda

        System.out.println("anon:   " + anon.apply(100) + "  class = " + anon.getClass().getName());
        System.out.println("lambda: " + lambda.apply(100) + "  class = " + lambda.getClass().getName());
    }
}
