// phase10-generated
function run(value) {
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(value), 'utf8');
}

function handle(req) {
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
