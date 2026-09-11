import * as crypto from "crypto";

export function verifyApiTokenSafe(inputToken: string, expectedToken: string): boolean {
    const a = Buffer.from(inputToken);
    const b = Buffer.from(expectedToken);
    if (a.length !== b.length) {
        return false;
    }
    return crypto.timingSafeEqual(a, b);
}
