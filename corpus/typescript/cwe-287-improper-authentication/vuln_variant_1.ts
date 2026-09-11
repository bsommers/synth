import { Request, Response } from "express";

export function authenticateByHeader(req: Request, res: Response): void {
    // Trusting unverified header directly for authentication
    // GOLD: CWE-287
    const claimedUserId = req.headers["x-user-id"];
    (req as any).user = { id: claimedUserId };
    res.send("Logged in");
}
