public class AccessViaInstance {
    static int total = 0;
    public static void main(String[] args) {
        AccessViaInstance a = new AccessViaInstance();
        a.total++;
        System.out.println(AccessViaInstance.total);
    }
}
