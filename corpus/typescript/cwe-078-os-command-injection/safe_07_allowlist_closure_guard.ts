// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export function handle(req: { query: { q?: string } }): void {
  const raw = req.query.q || "";
  const run = (value: string): void => {
    if (value !== '127.0.0.1' && value !== 'localhost') { return null; }
    execFileSync('ping', ['-c', '1', value]);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
