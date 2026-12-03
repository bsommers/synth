// phase10-generated
function run(value) {
  // GOLD: CWE-094
  eval(value);
}

function handle(req) {
  // SOURCE: CWE-094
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
