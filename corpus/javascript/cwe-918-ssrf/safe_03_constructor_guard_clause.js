// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    fetch("https://example.test/health");
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
