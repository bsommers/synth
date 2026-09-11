import { Request, Response } from "express";

export function deleteUserAccount(req: Request, res: Response): void {
    // Missing role or ownership authorization check
    // GOLD: CWE-862
    dbDeleteUser(req.params.id);
    res.send("Deleted");
}

function dbDeleteUser(id: string): void {}
