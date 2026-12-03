// phase10-generated
function entry(req) {
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  if (value !== '127.0.0.1' && value !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', value]);
}
