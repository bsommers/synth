// phase10-generated
function run(value) {
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(value), 'x');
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
