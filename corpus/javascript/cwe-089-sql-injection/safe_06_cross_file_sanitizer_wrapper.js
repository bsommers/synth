// phase10-generated
function entry(req) {
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  db.query('SELECT * FROM t WHERE n = ?', value);
}
