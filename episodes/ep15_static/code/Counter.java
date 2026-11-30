public class Counter {
    static int total = 0;   // one copy, shared
    int mine = 0;           // one copy per object

    Counter() { total++; mine++; }

    public static void main(String[] args) {
        Counter a = new Counter();
        Counter b = new Counter();
        Counter c = new Counter();
        System.out.println("total = " + Counter.total);
        System.out.println("a.mine = " + a.mine + ", b.mine = " + b.mine + ", c.mine = " + c.mine);
    }
}
