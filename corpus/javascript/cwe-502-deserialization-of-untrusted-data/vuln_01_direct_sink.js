// phase10-generated
function handle(req) {
  // SOURCE: CWE-502
  const raw = req.query.q || "";
  // GOLD: CWE-502
  require('vm').runInThisContext(raw);
}
