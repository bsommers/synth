// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

export function entry(req: { query: { q?: string } }): void {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value: string): void {
  sink(value);
}

function sink(value: string): void {
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  // GOLD: CWE-089
  db.query("SELECT * FROM t WHERE n = '" + value + "'");
}
