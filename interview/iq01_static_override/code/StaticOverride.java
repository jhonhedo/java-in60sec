class Parent2 {
    static String who() { return "Parent"; }
}
class Child2 extends Parent2 {
    @Override
    static String who() { return "Child"; }
}
