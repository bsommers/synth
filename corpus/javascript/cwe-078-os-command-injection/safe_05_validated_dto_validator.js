// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  if (dto.q !== '127.0.0.1' && dto.q !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', dto.q]);
}
