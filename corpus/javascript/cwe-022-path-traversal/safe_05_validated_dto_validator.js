// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(dto.q), 'utf8');
}
