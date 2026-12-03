// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    const buf = new Array(Math.min(parseInt(value, 10) || 0, 64));
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
