// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-020
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-020
    const buf = new Array(parseInt(this.saved, 10));
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
