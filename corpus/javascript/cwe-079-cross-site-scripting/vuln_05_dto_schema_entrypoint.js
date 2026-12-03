// phase10-generated
function handle(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-079
  const page = '<div>' + dto.q + '</div>';
}
