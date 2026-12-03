// phase10-generated
function handle(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-079
    const page = '<div>' + value + '</div>';
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
