import java.math.BigInteger;

/**
 * Demonstrates the difference between shallow and deep equality.
 *
 * @author Drue Coles
 */
void main() {
   int v1 = 123;
   int v2 = 123;
   IO.println(" int values: %d == %d is %b ".formatted(v1, v2, v1 == v2));

   BigInteger b1 = BigInteger.valueOf(123);
   BigInteger b2 = BigInteger.valueOf(123);

   // test shallow equality
   IO.println("BigIntegers: %s == %s is %b ".formatted(b1, b2, b1 == b2));

   // test deep equality
   IO.println("BigIntegers: %s.equals(%s) is %b ".formatted(b1, b2, b1.equals(b2)));
}
