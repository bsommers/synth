// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    const data = require('fs').readFileSync('/var/data/' + require('path').basename(this.saved), 'utf8');
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
