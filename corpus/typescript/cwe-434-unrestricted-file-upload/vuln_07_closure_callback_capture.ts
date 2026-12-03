// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export function handle(req: { query: { q?: string } }): void {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  const run = (value: string): void => {
    // GOLD: CWE-434
    writeFileSync('/var/uploads/' + value, 'x');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
