interface Payable {
    int LIMIT = 100;                       // public static final, always
    void pay(int amount);                  // public abstract
    default void receipt() { System.out.println("receipt from interface"); }
}
interface Refundable { void refund(); }

abstract class Account {
    protected int balance;                 // real state
    Account(int balance) { this.balance = balance; System.out.println("Account constructor runs"); }
    abstract void close();
}

class Wallet extends Account implements Payable, Refundable {   // one class, many interfaces
    Wallet() { super(50); }
    public void pay(int amount) { balance -= amount; }
    public void refund() { }
    void close() { }
}

public class Shapes {
    public static void main(String[] args) {
        Wallet w = new Wallet();
        w.pay(20);
        w.receipt();
        System.out.println("balance = " + w.balance);
        System.out.println("LIMIT = " + Payable.LIMIT);
    }
}
