// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    fetch("https://example.test/health");
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
