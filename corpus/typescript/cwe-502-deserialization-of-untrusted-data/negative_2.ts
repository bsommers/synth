// TypeScript Type-Guard Discipline: Schema Type-Guard Deserialization
interface UserConfig {
    theme: "light" | "dark";
    timeoutMs: number;
}

function isUserConfig(data: unknown): data is UserConfig {
    if (!data || typeof data !== "object") return false;
    const rec = data as Record<string, unknown>;
    return (rec.theme === "light" || rec.theme === "dark") && typeof rec.timeoutMs === "number";
}

export function parseSafeConfig(jsonText: string): UserConfig {
    const raw = JSON.parse(jsonText);
    if (!isUserConfig(raw)) {
        throw new Error("Invalid configuration schema");
    }
    return raw;
}
