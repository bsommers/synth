// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-918
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-918
    fetch(this.saved);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
