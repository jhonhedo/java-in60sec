public class Pass {
    static class Cup { int ml; Cup(int ml) { this.ml = ml; } }

    static void addInt(int n)        { n = n + 10; }
    static void fill(Cup c)          { c.ml = 500; }          // changes the object
    static void replace(Cup c)       { c = new Cup(999); }    // changes only the local copy

    public static void main(String[] args) {
        int n = 5;          addInt(n);   System.out.println("int after addInt:   " + n);
        Cup cup = new Cup(100); fill(cup);    System.out.println("cup after fill:     " + cup.ml);
        replace(cup);                    System.out.println("cup after replace:  " + cup.ml);
        String s = "hi";    s.concat("!"); System.out.println("string after concat: " + s);
    }
}
