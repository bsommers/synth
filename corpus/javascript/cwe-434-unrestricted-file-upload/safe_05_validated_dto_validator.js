// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(dto.q), 'x');
}
