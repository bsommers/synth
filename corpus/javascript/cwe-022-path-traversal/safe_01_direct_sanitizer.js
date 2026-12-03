// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(raw), 'utf8');
}
