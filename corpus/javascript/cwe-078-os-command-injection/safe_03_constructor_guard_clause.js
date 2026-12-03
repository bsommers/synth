// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    if (this.saved !== '127.0.0.1' && this.saved !== 'localhost') { return null; }
    require('child_process').execFileSync('ping', ['-c', '1', this.saved]);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
