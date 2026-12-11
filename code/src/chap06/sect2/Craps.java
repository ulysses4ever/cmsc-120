import java.util.concurrent.ThreadLocalRandom;

/**
 * Plays the game of Craps. The player rolls two dice. There are three possibilities for the
 * come-out roll:
 *    1. Natural (7 or 11) - player wins.
 *    2. Craps (2, 3, or 12) - player loses.
 *    3. In any other case, the player continues rolling until:
 *       a. Rolling the original sum (the point) - player wins.
 *       b. Rolling a 7 (seven out) - player loses.
 *
 * @author Drue Coles
 */
void main() {
   // come-out roll
   ThreadLocalRandom rand = ThreadLocalRandom.current();
   int die1 = rand.nextInt(1, 7);
   int die2 = rand.nextInt(1, 7);
   final int comeOutRoll = die1 + die2;
   IO.println("%d + %d = %d ".formatted(die1, die2, comeOutRoll));

   // check if player wins or loses on come-out roll
   if (comeOutRoll == 7 || comeOutRoll == 11) {
      IO.println("Natural. You win.");
      return;
   }
   if (comeOutRoll == 2 || comeOutRoll == 3 || comeOutRoll == 12) {
      IO.println("Craps. You lose.");
      return;
   }

   IO.println("The point is %d. ".formatted(comeOutRoll));

   int roll = 0; // ensures loop executes at least once

   // keep rolling until player matches point or rolls seven
   while (roll != comeOutRoll && roll != 7) {
      die1 = rand.nextInt(1, 7);
      die2 = rand.nextInt(1, 7);
      roll = die1 + die2;
      IO.println("%d + %d = %d ".formatted(die1, die2, roll));
   }

   if (roll == comeOutRoll) {
      IO.println("You rolled the point. You win.");
   } else {
      IO.println("Seven out. You lose.");
   }
}
