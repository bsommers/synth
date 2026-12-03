// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-502
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-502
    require('vm').runInThisContext(this.saved);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
