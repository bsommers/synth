// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
    db.query('SELECT * FROM t WHERE n = ?', this.saved);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
