public class Deep {
    static int depth = 0;
    static void call() { depth++; call(); }
    public static void main(String[] args) {
        try { call(); }
        catch (StackOverflowError e) { System.out.println(e + " after " + depth + " calls"); }
    }
}
