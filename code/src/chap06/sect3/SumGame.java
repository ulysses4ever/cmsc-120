import java.util.concurrent.ThreadLocalRandom;

/**
 * Estimates the probability of winning the Sum Game by Monte Carlo simulation. In this game, the
 * player rolls three dice and wins if one of the rolled numbers equals the sum of the other two.
 *
 * @author Drue Coles
 */
void main() {
   final int numGames = 100_000_000;
   int wins = 0;

   IO.println("Simulating %,d trials of the Sum Game... ".formatted(numGames));
   for (int i = 0; i < numGames; i++) {
      if (playerWins()) {
         wins++;
      }
   }

   double probability = (double) wins / numGames * 100;
   IO.println("Estimated probability of winning: %.3f%% ".formatted(probability));
}

/**
 * Simulates the Sum Game.
 *
 * @return true if the player wins and false otherwise
 */
boolean playerWins() {
   ThreadLocalRandom rand = ThreadLocalRandom.current();
   int a = rand.nextInt(1, 7);
   int b = rand.nextInt(1, 7);
   int c = rand.nextInt(1, 7);
   return a == b + c || b == a + c || c == a + b;
}
