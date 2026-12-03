// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-079
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-079
    const page = '<div>' + this.saved + '</div>';
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
