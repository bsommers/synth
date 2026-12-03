// phase10-generated
function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  // GOLD: CWE-022
  const data = require('fs').readFileSync('/var/data/' + dto.q, 'utf8');
}
