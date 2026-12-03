// phase10-generated
function entry(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-079
  const page = '<div>' + value + '</div>';
}
