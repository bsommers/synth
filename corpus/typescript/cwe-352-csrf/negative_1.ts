import { Request, Response } from "express";

export function changeEmailSafe(req: Request, res: Response): void {
    const sessionToken = req.session ? (req.session as any).csrfToken : null;
    if (!sessionToken || sessionToken !== req.headers["x-csrf-token"]) {
        res.status(403).send("Invalid CSRF token");
        return;
    }
    updateUserEmail(req.body.userId, req.body.newEmail);
    res.send("Email updated");
}

function updateUserEmail(userId: string, email: string): void {}
