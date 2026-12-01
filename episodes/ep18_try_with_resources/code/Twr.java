public class Twr {
    static class Conn implements AutoCloseable {
        final String name;
        Conn(String name) { this.name = name; System.out.println("open " + name); }
        public void close() { System.out.println("close " + name); }
    }
    public static void main(String[] args) {
        try (Conn db = new Conn("db"); Conn file = new Conn("file")) {
            System.out.println("working...");
            throw new IllegalStateException("boom");
        } catch (IllegalStateException e) {
            System.out.println("caught " + e.getMessage());
        }
    }
}
