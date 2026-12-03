// phase10-generated
function entry(req) {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  // GOLD: CWE-089
  db.query("SELECT * FROM t WHERE n = '" + value + "'");
}
