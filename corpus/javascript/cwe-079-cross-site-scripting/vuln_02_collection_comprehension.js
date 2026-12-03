// phase10-generated
function handle(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  // GOLD: CWE-079
  const page = '<div>' + blob + '</div>';
}
