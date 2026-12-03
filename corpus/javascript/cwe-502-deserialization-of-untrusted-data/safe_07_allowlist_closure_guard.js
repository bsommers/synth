// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    JSON.parse(value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
