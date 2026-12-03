// phase10-generated
function handle(req) {
  // SOURCE: CWE-502
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-502
  require('vm').runInThisContext(dto.q);
}
