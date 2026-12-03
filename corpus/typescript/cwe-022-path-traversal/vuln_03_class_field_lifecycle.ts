// phase10-generated
import { readFileSync, writeFileSync, appendFileSync } from "fs";
import { execSync, execFileSync, exec as execShell } from "child_process";
import { runInNewContext, runInThisContext } from "vm";
import { basename as pathBasename } from "path";
import { get as httpGet } from "http";

class Worker {
  saved: string;
  constructor() {
    this.saved = '';
  }
  store(req: { query: { q?: string } }) {
    // SOURCE: CWE-022
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-022
    const data = readFileSync('/var/data/' + this.saved, 'utf8');
  }
}

export function handle(req: { query: { q?: string } }): void {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
