// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  if (blob !== '127.0.0.1' && blob !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', blob]);
}
