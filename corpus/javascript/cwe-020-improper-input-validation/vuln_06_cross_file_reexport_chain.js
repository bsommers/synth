// phase10-generated
function entry(req) {
  // SOURCE: CWE-020
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-020
  const buf = new Array(parseInt(value, 10));
}
