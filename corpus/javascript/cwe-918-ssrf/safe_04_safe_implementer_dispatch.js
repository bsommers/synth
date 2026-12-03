// phase10-generated
function run(value) {
  fetch("https://example.test/health");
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
