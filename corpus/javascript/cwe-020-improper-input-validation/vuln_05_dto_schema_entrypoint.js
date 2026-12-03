// phase10-generated
function handle(req) {
  // SOURCE: CWE-020
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-020
  const buf = new Array(parseInt(dto.q, 10));
}
