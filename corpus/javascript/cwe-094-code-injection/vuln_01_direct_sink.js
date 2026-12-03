// phase10-generated
function handle(req) {
  // SOURCE: CWE-094
  const raw = req.query.q || "";
  // GOLD: CWE-094
  eval(raw);
}
