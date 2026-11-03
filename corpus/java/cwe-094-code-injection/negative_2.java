import java.util.Map;
import java.util.function.IntBinaryOperator;

public class negative_2 {
    private static final Map<String, IntBinaryOperator> OPS = Map.of(
        "add", Integer::sum,
        "sub", (a, b) -> a - b,
        "mul", (a, b) -> a * b
    );

    public int evaluateMetric(String opName, String rawLeft, String rawRight) {
        IntBinaryOperator op = OPS.get(opName);
        if (op == null) {
            throw new IllegalArgumentException("Unsupported metric operator");
        }
        return op.applyAsInt(Integer.parseInt(rawLeft), Integer.parseInt(rawRight));
    }
}
