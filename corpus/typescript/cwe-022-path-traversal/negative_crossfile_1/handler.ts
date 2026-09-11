import * as path from "path";
import { fetchFileContentSafe } from "./fileReader";

export function handleDownloadSafe(userFilename: string): Buffer {
    const base = "/public/files";
    const safeTarget = path.resolve(base, path.basename(userFilename));
    return fetchFileContentSafe(safeTarget);
}
