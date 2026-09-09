function safeMerge(target, source) {
    // Prototype discipline negative: reject __proto__, constructor, prototype
    for (const key of Object.keys(source)) {
        if (key === "__proto__" || key === "constructor" || key === "prototype") {
            continue;
        }
        if (typeof source[key] === "object" && source[key] !== null) {
            if (!target[key]) target[key] = Object.create(null);
            safeMerge(target[key], source[key]);
        } else {
            target[key] = source[key];
        }
    }
    return target;
}
