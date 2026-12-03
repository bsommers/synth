// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    // SOURCE: CWE-022
    this.saved = req.query.q || "";
  }
  run() {
    // GOLD: CWE-022
    const data = require('fs').readFileSync('/var/data/' + this.saved, 'utf8');
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
