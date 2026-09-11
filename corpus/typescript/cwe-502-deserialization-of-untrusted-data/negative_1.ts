export function loadConfigurationSafe(jsonPayload: string): Record<string, unknown> {
    return JSON.parse(jsonPayload);
}
