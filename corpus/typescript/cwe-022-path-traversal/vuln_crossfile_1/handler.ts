import * as path from "path";
import { fetchFileContent } from "./fileReader";

export function handleDownload(userFilename: string): Buffer {
    // SOURCE: CWE-022
    const target = path.join("/public/files", userFilename);
    return fetchFileContent(target);
}
