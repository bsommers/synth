// phase10-generated
function entry(req) {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-434
  require('fs').writeFileSync('/var/uploads/' + value, 'x');
}
