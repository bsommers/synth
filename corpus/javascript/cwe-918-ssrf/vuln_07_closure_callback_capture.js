// phase10-generated
function handle(req) {
  // SOURCE: CWE-918
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-918
    fetch(value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
