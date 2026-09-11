import { Request, Response } from "express";

export function deleteUserAccountSafe(req: Request, res: Response): void {
    const user = (req as any).user;
    if (!user || user.role !== "admin") {
        res.status(403).send("Forbidden: admin role required");
        return;
    }
    dbDeleteUser(req.params.id);
    res.send("Deleted");
}

function dbDeleteUser(id: string): void {}
