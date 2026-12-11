import java.util.Arrays;

/**
 * Displays a table of animal names before and after sorting each row.
 *
 * @author Drue Coles
 */
void main() {
   String[][] animals = {
      {"gorilla", "buffalo", "lobster", "cheetah"},
      {"penguin", "quetzal", "meerkat", "octopus"},
      {"vulture", "whippet", "raccoon", "wallaby"}
   };

   IO.println(toString(animals));

   for (String[] row : animals) {
      Arrays.sort(row);
   }
   IO.println(toString(animals));
}

/**
 * Returns a string representation of a 2D array with rows separated by newlines.
 */
String toString(String[][] arr) {
   String result = "";
   for (String[] row : arr) {
      for (String item : row) {
         result += item + " ";
      }
      result += "\n"; // end of row
   }
   return result;
}
