export function executeMathOp(op: string, val: number): number {
    if (op === "double") return val * 2;
    if (op === "square") return val * val;
    return val;
}
