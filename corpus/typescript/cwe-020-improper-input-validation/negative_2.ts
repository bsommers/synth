// TypeScript Type-Guard Discipline: runtime validation predicate
interface ValidatedEmail {
    readonly value: string;
}

function isValidEmail(val: unknown): val is ValidatedEmail {
    return typeof val === "string" && /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/.test(val);
}

export function registerUserSafe(rawInput: unknown): void {
    if (isValidEmail(rawInput)) {
        processEmail(rawInput.value);
    }
}

function processEmail(email: string): void {}
