// phase10-generated
async function handle(req) {
  // SOURCE: CWE-089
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
    // GOLD: CWE-089
    db.exec('SELECT ' + acc);
  } catch (err) {
    return;
  }
}
