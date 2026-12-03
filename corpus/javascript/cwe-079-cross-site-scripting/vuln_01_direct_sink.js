// phase10-generated
function handle(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  // GOLD: CWE-079
  const page = '<div>' + raw + '</div>';
}
