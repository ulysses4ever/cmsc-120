/**
 * Demonstrates escape sequences and Unicode characters.
 *
 * @author Drue Coles
 */
void main() {
   IO.println("A\tB\tC");
   IO.println("1\n2\n3");

   IO.println("She said, \"Attack!\"");
   IO.println("Slash: /");
   IO.println("Backslash: \\");

   String symbols = "\u03c0 \u21c6 \u266c \u222c \u2665 \u2605";
   IO.println("Unicode: " + symbols);
}
