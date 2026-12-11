import java.util.concurrent.ThreadLocalRandom;

/**
 * Flips two coins and outputs the results.
 *
 * @author Drue Coles
 */
void main() {
   ThreadLocalRandom rand = ThreadLocalRandom.current();

   // first flip: using if-else statement
   IO.print("Coin flip 1: ");
   if (rand.nextBoolean()) {
      IO.println("HEADS");
   } else {
      IO.println("TAILS");
   }

   // second flip: using if-else operator
   IO.println("Coin flip 2: " + (rand.nextBoolean() ? "HEADS" : "TAILS"));
}
