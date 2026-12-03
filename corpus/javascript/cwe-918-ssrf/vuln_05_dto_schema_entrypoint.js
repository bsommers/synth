// phase10-generated
function handle(req) {
  // SOURCE: CWE-918
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-918
  fetch(dto.q);
}
