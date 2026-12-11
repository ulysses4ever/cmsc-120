/**
 * Demonstrates string immutability.
 *
 * @author Drue Coles
 */
void main() {
   String animal = "quokka";
   IO.println(animal);

   // toUpperCase does not mutate the string
   IO.println(animal.toUpperCase());
   IO.println(animal);

   // changing the reference, not the referent
   animal = animal.toUpperCase();
   IO.println(animal);
}
