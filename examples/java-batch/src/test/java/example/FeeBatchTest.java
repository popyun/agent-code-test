package example;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.Collections;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class FeeBatchTest {
    @Test
    void matchesIndependentBoundaryExamples() throws IOException {
        Path fixtures = Paths.get("fixtures");
        assertEquals(Files.readAllLines(fixtures.resolve("expected.txt"), StandardCharsets.UTF_8),
                     FeeBatch.calculate(fixtures.resolve("amounts.txt")));
    }

    @Test
    void emptyBatchProducesNoRows(@TempDir Path dir) throws IOException {
        assertEquals(Collections.emptyList(), FeeBatch.calculate(Files.createFile(dir.resolve("empty"))));
    }

    @Test
    void rejectsFractionsSmallerThanOneCent(@TempDir Path dir) throws IOException {
        Path file = dir.resolve("fraction");
        Files.write(file, Collections.singletonList("1.001"), StandardCharsets.UTF_8);
        assertThrows(ArithmeticException.class, () -> FeeBatch.calculate(file));
    }
}
