// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-078
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-078
    require('child_process').execSync('ping -c 1 ' + this.saved);
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
