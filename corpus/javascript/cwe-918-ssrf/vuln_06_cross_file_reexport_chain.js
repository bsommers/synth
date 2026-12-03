// phase10-generated
function entry(req) {
  // SOURCE: CWE-918
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-918
  fetch(value);
}
