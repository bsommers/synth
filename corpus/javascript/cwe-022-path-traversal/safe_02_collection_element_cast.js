// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(blob), 'utf8');
}
