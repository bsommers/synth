// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(raw), 'x');
}
