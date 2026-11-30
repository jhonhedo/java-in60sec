import java.nio.file.*;
public class Checked {
    public static void main(String[] args) {
        String s = Files.readString(Path.of("config.txt"));
    }
}
