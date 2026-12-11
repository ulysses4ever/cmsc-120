import java.util.concurrent.ThreadLocalRandom;

/**
 * Rolls a pair of virtual dice and outputs the result.
 *
 * @author Drue Coles
 */
void main() {
   ThreadLocalRandom rand = ThreadLocalRandom.current();

   // roll dice and compute sum
   int die1 = rand.nextInt(1, 7);
   int die2 = rand.nextInt(1, 7);
   int sum = die1 + die2;

   IO.println("First die: " + die1);
   IO.println("Second die: " + die2);
   IO.println("Sum: " + sum);
}
