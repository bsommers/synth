// phase10-generated
function handle(req) {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  // GOLD: CWE-434
  require('fs').writeFileSync('/var/uploads/' + raw, 'x');
}
