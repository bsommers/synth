// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

function run(value: string): void {
  // GOLD: CWE-022
  const data = readFileSync('/var/data/' + value, 'utf8');
}

export function handle(req: { query: { q?: string } }): void {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const kind = "primary";
  if (kind === "primary") {
    run(raw);
  } else if (kind === "backup") {
    run(raw);
  } else {
    run(raw);
  }
}
