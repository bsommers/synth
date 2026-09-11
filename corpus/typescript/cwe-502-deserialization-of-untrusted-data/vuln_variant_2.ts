const serialize = require("node-serialize");

export function restoreSession(serializedState: string): any {
    // GOLD: CWE-502
    return serialize.unserialize(serializedState);
}
