// phase10-generated
function entry(req) {
  // SOURCE: CWE-502
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-502
  require('vm').runInThisContext(value);
}
