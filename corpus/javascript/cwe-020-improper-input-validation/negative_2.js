function parseConfiguration(rawConfig) {
    // Prototype discipline negative: safe dictionary creation and strict type validation
    const safeDict = Object.create(null);
    for (const key of Object.keys(rawConfig)) {
        if (typeof key === "string" && /^[a-zA-Z_][a-zA-Z0-9_]*$/.test(key)) {
            const val = rawConfig[key];
            if (typeof val === "string" || typeof val === "number" || typeof val === "boolean") {
                safeDict[key] = val;
            }
        }
    }
    return safeDict;
}
