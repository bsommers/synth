// phase10-generated
function handle(req) {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  const run = (value) => {
    const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
    // GOLD: CWE-089
    db.query("SELECT * FROM t WHERE n = '" + value + "'");
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
