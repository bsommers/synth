import { Response } from "express";

export function handleRedirectSafe(res: Response, targetUrl: string): void {
    const allowedUrls = ["https://example.com/home", "https://example.com/dashboard"];
    if (allowedUrls.includes(targetUrl)) {
        res.redirect(targetUrl);
    } else {
        res.redirect("/error");
    }
}
