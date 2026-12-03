// phase10-generated
function run(value) {
  if (value !== '127.0.0.1' && value !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', value]);
}

function handle(req) {
  const raw = req.query.q || "";
  const kind = "primary";
  if (kind === "primary") {
    run(raw);
  } else if (kind === "backup") {
    run(raw);
  } else {
    run(raw);
  }
}
