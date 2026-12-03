// phase10-generated
function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-022
    const data = require('fs').readFileSync('/var/data/' + value, 'utf8');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
