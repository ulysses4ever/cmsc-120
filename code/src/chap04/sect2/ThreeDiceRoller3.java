import java.util.Scanner;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Rolls three dice for two players and displays them in ascending order.
 *
 * @author Drue Coles
 */
void main() {
   Scanner in = new Scanner(System.in);
   IO.print("Enter number of sides: ");
   int sides = in.nextInt();
   IO.println("Player 1 rolls %s ".formatted(rollDice(sides)));
   IO.println("Player 2 rolls %s ".formatted(rollDice(sides)));
}

/**
 * Rolls three dice.
 *
 * @return a string with the three values in ascending order
 */
String rollDice(int sides) {
   ThreadLocalRandom rand = ThreadLocalRandom.current();
   int die1 = rand.nextInt(1, sides + 1);
   int die2 = rand.nextInt(1, sides + 1);
   int die3 = rand.nextInt(1, sides + 1);

   int lo = Math.min(die1, Math.min(die2, die3));
   int hi = Math.max(die1, Math.max(die2, die3));
   int mid = (die1 + die2 + die3) - lo - hi;

   return lo + "-" + mid + "-" + hi;
}
