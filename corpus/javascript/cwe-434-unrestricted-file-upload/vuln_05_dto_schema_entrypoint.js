// phase10-generated
function handle(req) {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-434
  require('fs').writeFileSync('/var/uploads/' + dto.q, 'x');
}
