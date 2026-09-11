// TypeScript Type-Guard Discipline: Discriminated Union Action Validator
type SafeAction =
    | { type: "increment"; amount: number }
    | { type: "reset" };

function isSafeAction(obj: any): obj is SafeAction {
    if (!obj || typeof obj !== "object") return false;
    if (obj.type === "reset") return true;
    if (obj.type === "increment" && typeof obj.amount === "number") return true;
    return false;
}

export function executeAction(payload: unknown, state: { count: number }): void {
    if (isSafeAction(payload)) {
        if (payload.type === "increment") {
            state.count += payload.amount;
        } else if (payload.type === "reset") {
            state.count = 0;
        }
    }
}
