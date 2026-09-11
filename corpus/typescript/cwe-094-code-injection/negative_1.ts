export function runSafeCalculation(op: "add" | "sub", a: number, b: number): number {
    if (op === "add") return a + b;
    if (op === "sub") return a - b;
    throw new Error("Invalid operator");
}
