// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export function handle(req: { query: { q?: string } }): void {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const run = (value: string): void => {
    // GOLD: CWE-022
    const data = readFileSync('/var/data/' + value, 'utf8');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
