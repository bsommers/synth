import { Request, Response } from "express";

export function changeEmail(req: Request, res: Response): void {
    // POST handler missing CSRF token validation
    // GOLD: CWE-352
    updateUserEmail(req.body.userId, req.body.newEmail);
    res.send("Email updated");
}

function updateUserEmail(userId: string, email: string): void {}
