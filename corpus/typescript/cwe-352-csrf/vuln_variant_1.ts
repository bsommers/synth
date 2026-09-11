import { Request, Response } from "express";

export function transferFunds(req: Request, res: Response): void {
    // State change via GET request without CSRF protection
    // GOLD: CWE-352
    executeTransfer(req.query.to as string, Number(req.query.amount));
    res.send("Transferred");
}

function executeTransfer(to: string, amount: number): void {}
