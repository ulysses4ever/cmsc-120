import java.util.Scanner;

/**
 * Performs integer exponentiation with a user-specified base and exponent.
 *
 * @author Drue Coles
 */
void main() {
   // prompt user and read input
   IO.print("Enter two integers (base and exponent): ");
   Scanner in = new Scanner(System.in);
   int base = in.nextInt();
   int exponent = in.nextInt();

   // format and display result as an equation
   int result = (int) Math.pow(base, exponent);
   IO.println("%d^%d = %,d ".formatted(base, exponent, result));
}
