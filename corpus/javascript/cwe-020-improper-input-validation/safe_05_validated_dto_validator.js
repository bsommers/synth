// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  const buf = new Array(Math.min(parseInt(dto.q, 10) || 0, 64));
}
