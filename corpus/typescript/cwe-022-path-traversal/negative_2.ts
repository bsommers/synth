import * as fs from "fs";
import * as path from "path";

// TypeScript Type-Guard Discipline: nominal branded type SafeRelativePath
export type SafeRelativePath = string & { readonly __brand: unique symbol };

function isSafeRelativePath(p: string): p is SafeRelativePath {
    return !p.includes("..") && !path.isAbsolute(p) && /^[a-zA-Z0-9_-]+\.[a-zA-Z0-9]+$/.test(p);
}

export function readGuardedFile(userPath: string): Buffer {
    if (!isSafeRelativePath(userPath)) {
        throw new Error("Path rejected by type guard");
    }
    return fs.readFileSync(path.join("/var/storage", userPath));
}
