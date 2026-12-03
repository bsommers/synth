// phase10-generated
function handle(req) {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  // GOLD: CWE-434
  require('fs').writeFileSync('/var/uploads/' + blob, 'x');
}
