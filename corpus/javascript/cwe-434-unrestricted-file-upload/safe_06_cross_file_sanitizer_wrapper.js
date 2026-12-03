// phase10-generated
function entry(req) {
  const raw = req.query.q || "";
  mid(raw);
}

function mid(value) {
  sink(value);
}

function sink(value) {
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(value), 'x');
}
