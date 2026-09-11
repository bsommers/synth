import { runScript } from "./evaluator";

export function handleUserScript(code: string): any {
    // SOURCE: CWE-094
    return runScript(code);
}
