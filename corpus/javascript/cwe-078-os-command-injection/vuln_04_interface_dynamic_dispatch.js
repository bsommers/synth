// phase10-generated
function run(value) {
  // GOLD: CWE-078
  require('child_process').execSync('ping -c 1 ' + value);
}

function handle(req) {
  // SOURCE: CWE-078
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
