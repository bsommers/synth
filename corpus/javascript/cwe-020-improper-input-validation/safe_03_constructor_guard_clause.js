// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    const buf = new Array(Math.min(parseInt(this.saved, 10) || 0, 64));
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
