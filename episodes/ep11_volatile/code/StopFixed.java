public class StopFixed {
    static volatile boolean running = true;
    public static void main(String[] args) throws Exception {
        Thread worker = new Thread(() -> {
            long n = 0;
            while (running) { n++; }
            System.out.println("worker stopped");
        });
        worker.start();
        Thread.sleep(1000);
        running = false;
        System.out.println("main: running = false");
        worker.join(5000);
        System.out.println(worker.isAlive() ? "worker STILL RUNNING after 5 s" : "done");
        System.exit(0);
    }
}
