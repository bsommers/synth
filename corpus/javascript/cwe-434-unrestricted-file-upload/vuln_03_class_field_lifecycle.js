// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-434
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-434
    require('fs').writeFileSync('/var/uploads/' + this.saved, 'x');
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
