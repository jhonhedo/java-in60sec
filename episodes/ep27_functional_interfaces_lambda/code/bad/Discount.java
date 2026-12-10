@FunctionalInterface
interface Discount {
    int apply(int price);
    int undo(int price);
}
