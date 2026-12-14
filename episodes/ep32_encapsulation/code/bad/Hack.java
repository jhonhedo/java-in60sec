class Account { private int balance = 100; }
public class Hack { public static void main(String[] a) { new Account().balance = -1_000_000; } }
