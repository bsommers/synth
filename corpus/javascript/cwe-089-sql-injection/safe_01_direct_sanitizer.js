// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  db.query('SELECT * FROM t WHERE n = ?', raw);
}
