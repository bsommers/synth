import * as jwt from "jsonwebtoken";

export function signAuthToken(payload: object): string {
    // Hardcoded secret key
    // GOLD: CWE-798
    return jwt.sign(payload, "static-insecure-jwt-signing-secret-9988");
}
