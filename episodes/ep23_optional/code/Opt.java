import java.util.*;

public class Opt {
    record User(String name, String city) {}
    static Map<Integer, User> db = Map.of(1, new User("john", "Pune"), 2, new User("ana", null));

    static User findUserOld(int id) { return db.get(id); }                       // may return null
    static Optional<User> findUser(int id) { return Optional.ofNullable(db.get(id)); }

    static String fallback() { System.out.println("  fallback() called"); return "guest"; }

    public static void main(String[] args) {
        try { System.out.println(findUserOld(9).name()); }
        catch (NullPointerException e) { System.out.println("old way: NullPointerException"); }

        System.out.println(findUser(9).map(User::name).orElse("guest"));
        System.out.println(findUser(2).map(User::city).orElse("unknown city"));

        System.out.println("orElse, user found:");
        System.out.println(findUser(1).map(User::name).orElse(fallback()));
        System.out.println("orElseGet, user found:");
        System.out.println(findUser(1).map(User::name).orElseGet(Opt::fallback));

        try { Optional.of(null); }
        catch (NullPointerException e) { System.out.println("Optional.of(null): NullPointerException"); }
    }
}
