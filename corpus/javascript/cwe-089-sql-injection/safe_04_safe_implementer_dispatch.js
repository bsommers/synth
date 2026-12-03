// phase10-generated
function run(value) {
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  db.query('SELECT * FROM t WHERE n = ?', value);
}

function handle(req) {
  const raw = req.query.q || "";
  const kind = "primary";
  if (kind === "primary") {
    run(raw);
  } else if (kind === "backup") {
    run(raw);
  } else {
    run(raw);
  }
}
