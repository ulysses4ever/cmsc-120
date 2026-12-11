/**
 * Demonstrates the use of StringBuilders for mutable character sequences.
 *
 * @author Drue Coles
 */
void main() {
   StringBuilder country = new StringBuilder("FINLAND");
   IO.println(country);
   country.replace(0, 3, "ICE"); // mutator
   IO.println(country);

   StringBuilder word = new StringBuilder("GATEMAN");
   IO.println(word);
   word.reverse(); // mutator
   IO.println(word);
}
