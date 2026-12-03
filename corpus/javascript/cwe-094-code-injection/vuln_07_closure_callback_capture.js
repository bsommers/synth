// phase10-generated
function handle(req) {
  // SOURCE: CWE-094
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-094
    eval(value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
