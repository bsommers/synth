// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(blob), 'x');
}
