// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  fetch("https://example.test/health");
}
