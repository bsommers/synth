// phase10-generated
function run(value) {
  // GOLD: CWE-434
  require('fs').writeFileSync('/var/uploads/' + value, 'x');
}

function handle(req) {
  // SOURCE: CWE-434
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
