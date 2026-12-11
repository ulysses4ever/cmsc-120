import java.util.Scanner;

/**
 * Calculates the sum of consecutive positive integers up to a user-specified limit.
 *
 * @author Drue Coles
 */
void main() {
   IO.print("Enter a positive integer: ");
   Scanner in = new Scanner(System.in);
   final int limit = in.nextInt();
   int sum = 0;
   int next = 1;

   while (next <= limit) {
      sum += next;
      next++;
   }

   IO.println("1 + 2 + 3 + ... + %,d = %,d ".formatted(limit, sum));
}
