// phase10-generated
function handle(req) {
  // SOURCE: CWE-094
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-094
  eval(dto.q);
}
