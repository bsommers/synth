// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export async function handle(req: { query: { q?: string } }): void {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    // GOLD: CWE-078
    execShell('ping -c 1 ' + acc);
  } catch (err) {
    return;
  }
}
