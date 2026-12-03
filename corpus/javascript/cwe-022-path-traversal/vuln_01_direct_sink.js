// phase10-generated
function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  // GOLD: CWE-022
  const data = require('fs').readFileSync('/var/data/' + raw, 'utf8');
}
