// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  if (raw !== '127.0.0.1' && raw !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', raw]);
}
