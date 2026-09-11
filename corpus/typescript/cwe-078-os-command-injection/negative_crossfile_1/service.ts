import { runSafeSystemCmd } from "./executor";

export function processInputSafe(userInput: string): void {
    runSafeSystemCmd("whois", [userInput]);
}
