import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.Currency;

/**
 * Demonstrates the use of factory methods to create Currency and LocalDate objects.
 *
 * @author Drue Coles
 */
void main() {
    // display four currency symbols
    String eur = Currency.getInstance("EUR").getSymbol(); // euro
    String gbp = Currency.getInstance("GBP").getSymbol(); // pound
    String jpy = Currency.getInstance("JPY").getSymbol(); // yen
    String usd = Currency.getInstance("USD").getSymbol(); // dollar
    IO.println("Currency symbols: %s %s %s %s ".formatted(eur, gbp, jpy, usd));

    // display a historical date and today's date
    LocalDate apollo11 = LocalDate.of(1969, 7, 20);
    LocalDate today = LocalDate.now();
    DateTimeFormatter fmt = DateTimeFormatter.ofPattern("EEEE, MMMM d, uuuu");
    IO.println("First moon landing: %s ".formatted(apollo11.format(fmt)));
    IO.println("Today: %s ".formatted(today.format(fmt)));
}
