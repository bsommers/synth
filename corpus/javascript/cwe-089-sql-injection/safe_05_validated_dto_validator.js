// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  db.query('SELECT * FROM t WHERE n = ?', dto.q);
}
