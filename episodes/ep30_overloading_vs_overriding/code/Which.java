class Animal { String sound() { return "..."; } }
class Dog extends Animal { @Override String sound() { return "woof"; } }

public class Which {
    static String describe(Animal a) { return "describe(Animal)"; }   // overload 1
    static String describe(Dog d)    { return "describe(Dog)"; }      // overload 2

    public static void main(String[] args) {
        Animal a = new Dog();
        System.out.println("a.sound():   " + a.sound());      // overriding: runtime object
        System.out.println("describe(a): " + describe(a));    // overloading: compile-time type
        System.out.println("describe((Dog) a): " + describe((Dog) a));
    }
}
