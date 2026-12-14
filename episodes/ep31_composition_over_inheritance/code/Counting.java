import java.util.*;

// Inheritance: extend HashSet and count every element added
class CountingSet<E> extends HashSet<E> {
    int added = 0;
    @Override public boolean add(E e) { added++; return super.add(e); }
    @Override public boolean addAll(Collection<? extends E> c) { added += c.size(); return super.addAll(c); }
}

// Composition: wrap a Set and forward to it
class CountingSet2<E> {
    private final Set<E> set = new HashSet<>();
    int added = 0;
    public boolean add(E e) { added++; return set.add(e); }
    public boolean addAll(Collection<? extends E> c) { added += c.size(); return set.addAll(c); }
}

public class Counting {
    public static void main(String[] args) {
        CountingSet<String> s = new CountingSet<>();
        s.addAll(List.of("a", "b", "c"));
        System.out.println("inheritance: added = " + s.added);

        CountingSet2<String> s2 = new CountingSet2<>();
        s2.addAll(List.of("a", "b", "c"));
        System.out.println("composition: added = " + s2.added);
    }
}
