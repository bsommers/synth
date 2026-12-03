// phase10-generated
function run(value) {
  // GOLD: CWE-020
  const buf = new Array(parseInt(value, 10));
}

function handle(req) {
  // SOURCE: CWE-020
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
