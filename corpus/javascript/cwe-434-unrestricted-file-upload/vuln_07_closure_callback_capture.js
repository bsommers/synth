// phase10-generated
function handle(req) {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-434
    require('fs').writeFileSync('/var/uploads/' + value, 'x');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
