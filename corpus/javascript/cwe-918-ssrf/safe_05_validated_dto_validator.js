// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const dto = { q: raw, op: 'use' };
  fetch("https://example.test/health");
}
