import { Response } from "express";

export function sendGreeting(res: Response, name: string): void {
    // GOLD: CWE-079
    res.send(`<h1>Hello ${name}</h1>`);
}
