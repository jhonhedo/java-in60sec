public class Finally {
    static int test() {
        try { return 1; }
        finally { System.out.println("finally runs, even after return"); }
    }
    public static void main(String[] args) {
        final int x = 5;
        System.out.println("result = " + test());
    }
    @Override protected void finalize() { }
}
