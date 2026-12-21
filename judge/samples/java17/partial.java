import java.util.Scanner;

// Correct only when both numbers are non-negative -> some tests pass, some fail (PARTIAL).
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (sc.hasNextLong()) {
            long a = sc.nextLong();
            long b = sc.nextLong();
            System.out.println((a < 0 || b < 0) ? 0 : (a + b));
        }
    }
}
