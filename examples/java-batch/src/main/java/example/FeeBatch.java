package example;

import java.io.IOException;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

public final class FeeBatch {
    private static final BigDecimal THRESHOLD = new BigDecimal("100.00");

    private FeeBatch() { }

    static List<String> calculate(Path input) throws IOException {
        List<String> fees = new ArrayList<>();
        for (String line : Files.readAllLines(input, StandardCharsets.UTF_8)) {
            BigDecimal amount = new BigDecimal(line).setScale(2, RoundingMode.UNNECESSARY);
            if (amount.signum() < 0) {
                throw new IllegalArgumentException("Negative amount");
            }
            fees.add(amount.compareTo(THRESHOLD) >= 0 ? "2.00" : "0.00");
        }
        return fees;
    }

    public static void main(String[] args) throws IOException {
        if (args.length != 1) {
            throw new IllegalArgumentException("Expected a UTF-8 input file with one amount per line");
        }
        calculate(Paths.get(args[0])).forEach(System.out::println);
    }
}
