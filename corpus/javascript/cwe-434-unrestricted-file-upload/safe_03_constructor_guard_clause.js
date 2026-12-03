// phase10-generated
class Worker {
  constructor() {
    this.saved = '';
  }
  store(req) {
    this.saved = req.query.q || "";
  }
  run() {
    require('fs').writeFileSync('/var/uploads/' + require('path').basename(this.saved), 'x');
  }
}

function handle(req) {
  const worker = new Worker();
  worker.store(req);
  worker.run();
}
