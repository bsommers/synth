// phase10-generated
function handle(req) {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  const parts = String(raw).split('');
  let blob = '';
  for (const ch of parts) {
    blob += ch;
  }
  // GOLD: CWE-078
  require('child_process').execSync('ping -c 1 ' + blob);
}
