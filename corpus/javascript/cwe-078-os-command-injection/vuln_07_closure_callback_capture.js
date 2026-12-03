// phase10-generated
function handle(req) {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  const run = (value) => {
    // GOLD: CWE-078
    require('child_process').execSync('ping -c 1 ' + value);
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
