public class Race {
    static int count = 0;
    public static void main(String[] args) throws Exception {
        Runnable task = () -> { for (int i = 0; i < 100_000; i++) count++; };
        Thread t1 = new Thread(task), t2 = new Thread(task);
        t1.start(); t2.start(); t1.join(); t2.join();
        System.out.println("count = " + count);
    }
}
