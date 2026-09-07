import java.util.Map;

public class negative_interproc_1 {
    // A fixed dispatch table: user input selects an operation but never supplies one.
    private static final Map<String, java.util.function.DoubleBinaryOperator> OPERATIONS =
            Map.of(
                    "add", (a, b) -> a + b,
                    "subtract", (a, b) -> a - b,
                    "multiply", (a, b) -> a * b);

    public double handleCalculationRequest(String operationName, double a, double b) {
        return resolveAndCompute(operationName, a, b);
    }

    // Sanitizer lives here, one hop before the sink: the name is resolved against a fixed table,
    // so nothing attacker-supplied is ever interpreted as code.
    private double resolveAndCompute(String operationName, double a, double b) {
        var operation = OPERATIONS.get(operationName);
        if (operation == null) {
            throw new IllegalArgumentException("unsupported operation");
        }
        return apply(operation, a, b);
    }

    private double apply(java.util.function.DoubleBinaryOperator operation, double a, double b) {
        return operation.applyAsDouble(a, b);
    }
}
