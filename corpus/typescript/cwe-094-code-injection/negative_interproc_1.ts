function evaluateOperation(op: string, a: number, b: number): number {
    const table: Record<string, (x: number, y: number) => number> = {
        "+": (x, y) => x + y,
        "-": (x, y) => x - y,
    };
    return (table[op] ?? ((x, y) => 0))(a, b);
}

export function handleComputeSafe(op: string, a: number, b: number): number {
    return evaluateOperation(op, a, b);
}
