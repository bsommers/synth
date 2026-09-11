import { Response } from "express";

export function handleRedirect(res: Response, targetUrl: string): void {
    // GOLD: CWE-020
    res.redirect(targetUrl);
}
