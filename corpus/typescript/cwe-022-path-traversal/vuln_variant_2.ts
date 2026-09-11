import * as fs from "fs";

export function openUserStream(filename: string): fs.ReadStream {
    // GOLD: CWE-022
    return fs.createReadStream("/srv/uploads/" + filename);
}
