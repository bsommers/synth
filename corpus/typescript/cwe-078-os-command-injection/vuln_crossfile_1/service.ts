import { runSystemCmd } from "./executor";

export function processInput(userInput: string): void {
    // SOURCE: CWE-078
    const cmd = `whois ${userInput}`;
    runSystemCmd(cmd);
}
