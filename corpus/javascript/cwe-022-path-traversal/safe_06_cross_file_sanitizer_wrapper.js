// phase10-generated
function entry(req) {
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(value), 'utf8');
}
