import { Request, Response } from "express";

export function resetSystemPasswordSafe(req: Request, res: Response): void {
    const session = (req as any).session;
    if (!session || !session.isAuthenticated) {
        res.status(401).send("Authentication required");
        return;
    }
    performPasswordReset(req.body.username, req.body.newPassword);
    res.send("Password reset successfully");
}

function performPasswordReset(u: string, p: string): void {}
