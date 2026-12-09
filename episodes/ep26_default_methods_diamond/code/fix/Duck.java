interface Flyer   { default String move() { return "fly"; } }
interface Swimmer { default String move() { return "swim"; } }
class Duck implements Flyer, Swimmer {
    @Override public String move() { return Flyer.super.move() + " and " + Swimmer.super.move(); }
    public static void main(String[] a) { System.out.println(new Duck().move()); }
}
