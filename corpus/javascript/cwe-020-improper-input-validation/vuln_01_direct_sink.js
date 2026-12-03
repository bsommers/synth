// phase10-generated
function handle(req) {
  // SOURCE: CWE-020
  const raw = req.query.q || "";
  // GOLD: CWE-020
  const buf = new Array(parseInt(raw, 10));
}
