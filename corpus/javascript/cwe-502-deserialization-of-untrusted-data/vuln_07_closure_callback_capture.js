// phase10-generated
function handle(req) {
  // SOURCE: CWE-502
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-502
    require('vm').runInThisContext(value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
