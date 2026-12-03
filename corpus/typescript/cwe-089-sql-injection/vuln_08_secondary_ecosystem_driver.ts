// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export async function handle(req: { query: { q?: string } }): void {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
    // GOLD: CWE-089
    db.exec('SELECT ' + acc);
  } catch (err) {
    return;
  }
}
