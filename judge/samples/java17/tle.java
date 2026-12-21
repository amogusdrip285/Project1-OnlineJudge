public class Main {
    public static volatile int sink = 0;

    public static void main(String[] args) {
        while (true) {
            sink++;
        }
    }
}
