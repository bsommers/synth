// phase10-generated
function handle(req) {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  // GOLD: CWE-089
  db.query("SELECT * FROM t WHERE n = '" + raw + "'");
}
