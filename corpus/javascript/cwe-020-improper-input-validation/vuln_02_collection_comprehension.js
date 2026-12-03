// phase10-generated
function handle(req) {
  // SOURCE: CWE-020
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  // GOLD: CWE-020
  const buf = new Array(parseInt(blob, 10));
}
