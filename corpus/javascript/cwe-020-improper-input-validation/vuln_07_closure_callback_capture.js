// phase10-generated
function handle(req) {
  // SOURCE: CWE-020
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-020
    const buf = new Array(parseInt(value, 10));
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
