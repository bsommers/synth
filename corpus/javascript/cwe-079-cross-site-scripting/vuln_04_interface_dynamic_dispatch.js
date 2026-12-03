// phase10-generated
function run(value) {
  // GOLD: CWE-079
  const page = '<div>' + value + '</div>';
}

function handle(req) {
  // SOURCE: CWE-079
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
