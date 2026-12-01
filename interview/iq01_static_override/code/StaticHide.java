class Parent {
    static String who() { return "Parent"; }
}
class Child extends Parent {
    static String who() { return "Child"; }
}
public class StaticHide {
    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.who());
    }
}
