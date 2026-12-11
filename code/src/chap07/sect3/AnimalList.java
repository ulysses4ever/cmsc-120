import java.util.ArrayList;

/**
 * Demonstrates basic operations of the ArrayList class.
 *
 * @author Drue Coles
 */
void main() {
   ArrayList<String> animals = new ArrayList<>();
   animals.add("ant");
   animals.add("bat");
   animals.add("cow");
   animals.add("fox");
   animals.add("yak");
   IO.println(animals); // => [ant, bat, cow, fox, yak]

   animals.add(2, "emu");
   IO.println(animals); // => [ant, bat, emu, cow, fox, yak]

   animals.set(3, "pig");
   IO.println(animals); // => [ant, bat, emu, pig, fox, yak]

   animals.remove(3);
   IO.println(animals); // => [ant, bat, emu, fox, yak]

   animals.remove("fox");
   IO.println(animals); // => [ant, bat, emu, yak]
}
