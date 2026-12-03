// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    const page = String(this.saved);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
