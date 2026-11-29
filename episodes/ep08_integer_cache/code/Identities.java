public class Identities {
    public static void main(String[] args) {
        Integer a = 127, b = 127, c = 128, d = 128;
        System.out.printf("a=Integer@%x b=Integer@%x c=Integer@%x d=Integer@%x%n",
            System.identityHashCode(a), System.identityHashCode(b), System.identityHashCode(c), System.identityHashCode(d));
    }
}
