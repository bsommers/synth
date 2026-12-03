// phase10-generated
function handle(req) {
  // SOURCE: CWE-918
  const raw = req.query.q || "";
  // GOLD: CWE-918
  fetch(raw);
}
