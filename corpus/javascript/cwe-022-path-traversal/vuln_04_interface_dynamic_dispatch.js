// phase10-generated
function run(value) {
  // GOLD: CWE-022
  const data = require('fs').readFileSync('/var/data/' + value, 'utf8');
}

function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const kind = "primary";
  if (kind === "primary") {
    run(raw);
  } else if (kind === "backup") {
    run(raw);
  } else {
    run(raw);
  }
}
