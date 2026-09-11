import { Response } from "express";

function executeRedirect(res: Response, url: string): void {
    // GOLD: CWE-020
    res.redirect(url);
}

export function processRedirect(res: Response, untrustedUrl: string): void {
    // SOURCE: CWE-020
    executeRedirect(res, untrustedUrl);
}
