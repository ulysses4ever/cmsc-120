import java.math.BigInteger;
import java.util.Scanner;

/**
 * Performs unbounded integer exponentiation with a user-specified base and exponent.
 *
 * @author Drue Coles
 */
void main() {
   // prompt the user and read input
   IO.print("Enter two integers (base and exponent): ");
   Scanner in = new Scanner(System.in);
   BigInteger base = in.nextBigInteger();
   int exponent = in.nextInt();

   BigInteger result = base.pow(exponent);

   // format and display result as an equation
   IO.println("%d^%d = %,d ".formatted(base, exponent, result));
}
