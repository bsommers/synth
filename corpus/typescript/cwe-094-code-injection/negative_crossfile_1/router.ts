import { executeMathOp } from "./evaluator";

export function handleUserScriptSafe(opName: string, val: number): number {
    return executeMathOp(opName, val);
}
