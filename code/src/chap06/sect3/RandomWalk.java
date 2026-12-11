import java.util.Scanner;
import java.util.concurrent.ThreadLocalRandom;

/**
 * Estimates by Monte Carlo simulation the expected number of steps for a random walk that starts
 * at the center of a circle of given radius and continues until it exits the circle.
 *
 * @author Drue Coles
 */
void main() {
   Scanner in = new Scanner(System.in);
   IO.print("Enter radius of circle: ");
   int radius = in.nextInt();
   final int numWalks = 100_000;
   int numSteps = 0; // total over all walks

   // Monte Carlo simulation
   IO.println("Simulating %,d random walks... ".formatted(numWalks));
   for (int i = 0; i < numWalks; i++) {
      numSteps += randomWalk(radius);
   }

   double expectedSteps = (double) numSteps / numWalks;
   IO.println("Expected length of random walk: %,d steps. ".formatted((int) expectedSteps));
}

/**
 * Simulates a random walk that starts at the center of a circle of given radius and continues
 * until it exits the circle.
 *
 * @return the number of steps
 */
int randomWalk(int radius) {
   int steps = 0;
   int x = 0; // x-coordinate of current position
   int y = 0; // y-coordinate of current position

   ThreadLocalRandom rand = ThreadLocalRandom.current();

   // take random steps while the point remains in the circle
   while (x * x + y * y <= radius * radius) {
      switch (rand.nextInt(4)) { // move one unit in a random cardinal direction
         case 0 -> x++;
         case 1 -> x--;
         case 2 -> y++;
         case 3 -> y--;
      }
      steps++;
   }

   return steps;
}
