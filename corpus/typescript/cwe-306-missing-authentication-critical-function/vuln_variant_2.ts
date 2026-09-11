import { Request, Response } from "express";

export function shutdownServer(req: Request, res: Response): void {
    // Administrative shutdown invoked without session/identity validation
    // GOLD: CWE-306
    process.exit(0);
}
