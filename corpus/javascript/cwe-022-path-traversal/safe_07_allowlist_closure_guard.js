// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    const data = require('fs').readFileSync('/var/data/' + require('path').basename(value), 'utf8');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
