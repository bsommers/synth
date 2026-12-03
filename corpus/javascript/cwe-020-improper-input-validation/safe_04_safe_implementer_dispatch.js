// phase10-generated
function run(value) {
  const buf = new Array(Math.min(parseInt(value, 10) || 0, 64));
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
