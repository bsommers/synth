// phase10-generated
function entry(req) {
  // SOURCE: CWE-094
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-094
  eval(value);
}
