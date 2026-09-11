import * as jwt from "jsonwebtoken";

export function signAuthTokenSafe(payload: object): string {
    const secret = process.env.JWT_SECRET;
    if (!secret) {
        throw new Error("JWT_SECRET environment variable is missing");
    }
    return jwt.sign(payload, secret);
}
