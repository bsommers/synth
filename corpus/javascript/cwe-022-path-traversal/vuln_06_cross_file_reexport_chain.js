// phase10-generated
function entry(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-022
  const data = require('fs').readFileSync('/var/data/' + value, 'utf8');
}
