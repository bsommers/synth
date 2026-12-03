// phase10-generated
function entry(req) {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  // GOLD: CWE-078
  require('child_process').execSync('ping -c 1 ' + value);
}
