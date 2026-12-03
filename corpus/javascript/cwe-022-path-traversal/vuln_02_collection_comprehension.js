// phase10-generated
function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  // GOLD: CWE-022
  const data = require('fs').readFileSync('/var/data/' + blob, 'utf8');
}
