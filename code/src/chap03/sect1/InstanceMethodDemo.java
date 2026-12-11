/**
 * Demonstrates instance methods of the String class and method chaining.
 *
 * @author Drue Coles
 */
void main() {
     String s1 = "capybara";
     IO.println(s1);
     IO.println(s1.replace('a', 'o'));

     // swap halves
     int n = s1.length();
     String left = s1.substring(0, n / 2);
     String right = s1.substring(n / 2);
     IO.println(right + left);

     IO.println(s1.replace("pyba", "").repeat(2));
 }
