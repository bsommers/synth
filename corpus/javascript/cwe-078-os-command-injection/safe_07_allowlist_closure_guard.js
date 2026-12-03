// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    if (value !== '127.0.0.1' && value !== 'localhost') { return null; }
    require('child_process').execFileSync('ping', ['-c', '1', value]);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
