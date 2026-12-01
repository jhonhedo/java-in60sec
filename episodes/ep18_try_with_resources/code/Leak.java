public class Leak {
    static class Conn {
        Conn() { System.out.println("open db"); }
        void close() { System.out.println("close db"); }
    }
    public static void main(String[] args) {
        try {
            Conn db = new Conn();
            System.out.println("working...");
            if (true) throw new IllegalStateException("boom");
            db.close();
        } catch (IllegalStateException e) {
            System.out.println("caught " + e.getMessage());
        }
    }
}
