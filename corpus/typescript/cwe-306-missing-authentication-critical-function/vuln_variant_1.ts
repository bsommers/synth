import { Request, Response } from "express";

export function resetSystemPassword(req: Request, res: Response): void {
    // Public endpoint allows resetting admin password without authentication
    // GOLD: CWE-306
    performPasswordReset(req.body.username, req.body.newPassword);
    res.send("Password reset successfully");
}

function performPasswordReset(u: string, p: string): void {}
