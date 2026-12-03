// phase10-generated
async function handle(req) {
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
    db.query('SELECT * FROM t WHERE n = ?', acc);
  } catch (err) {
    return;
  }
}
