// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
    db.query('SELECT * FROM t WHERE n = ?', value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
