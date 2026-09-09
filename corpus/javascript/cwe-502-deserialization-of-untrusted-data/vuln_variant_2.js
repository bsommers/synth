function mergeObjects(target, source) {
    for (const key of Object.keys(source)) {
        // Prototype pollution vulnerability: unchecked recursive copy into __proto__
        if (typeof source[key] === "object" && source[key] !== null) {
            if (!target[key]) target[key] = {};
            // GOLD: CWE-502
            mergeObjects(target[key], source[key]);
        } else {
            target[key] = source[key];
        }
    }
    return target;
}
