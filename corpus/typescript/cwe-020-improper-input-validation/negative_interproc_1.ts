import { Response } from "express";

function executeRedirectSafe(res: Response, url: string): void {
    res.redirect(url);
}

export function processRedirectSafe(res: Response, untrustedUrl: string): void {
    const url = untrustedUrl.startsWith("/") ? untrustedUrl : "/";
    executeRedirectSafe(res, url);
}
