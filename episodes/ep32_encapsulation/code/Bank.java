class OpenAccount { public int balance = 100; }          // no protection

class Account {
    private int balance = 100;                           // hidden
    public int getBalance() { return balance; }
    public void withdraw(int amount) {
        if (amount <= 0 || amount > balance) throw new IllegalArgumentException("invalid amount: " + amount);
        balance -= amount;
    }
}

public class Bank {
    public static void main(String[] args) {
        OpenAccount open = new OpenAccount();
        open.balance = -1_000_000;
        System.out.println("public field:  balance = " + open.balance);

        Account acc = new Account();
        acc.withdraw(30);
        System.out.println("private field: balance = " + acc.getBalance());
        try { acc.withdraw(1_000_000); }
        catch (IllegalArgumentException e) { System.out.println("rejected: " + e.getMessage()); }
        System.out.println("private field: balance = " + acc.getBalance());
    }
}
