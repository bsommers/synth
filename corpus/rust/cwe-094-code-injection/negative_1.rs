// Ordinary negative: no dynamic invocation at all — a fixed, statically-known set of named
// operations, never arbitrary attacker-influenced code.
fn evaluate_formula(operation_name: &str, a: f64, b: f64) -> Result<f64, String> {
    match operation_name {
        "add" => Ok(a + b),
        "subtract" => Ok(a - b),
        "multiply" => Ok(a * b),
        other => Err(format!("unsupported operation: {}", other)),
    }
}
