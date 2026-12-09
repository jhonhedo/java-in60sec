interface Flyer { default String move() { return "fly"; } }
class Machine { public String move() { return "roll"; } }
class Robot extends Machine implements Flyer {
    public static void main(String[] a) { System.out.println(new Robot().move()); }
}
