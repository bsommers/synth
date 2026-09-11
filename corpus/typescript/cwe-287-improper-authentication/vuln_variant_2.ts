export function verifyApiToken(inputToken: string, expectedToken: string): boolean {
    // Vulnerable non-constant-time token comparison
    // GOLD: CWE-287
    return inputToken == expectedToken;
}
