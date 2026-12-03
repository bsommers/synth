// phase10-generated
async function handle(req) {
  // SOURCE: CWE-502
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    // GOLD: CWE-502
    require('vm').runInNewContext(acc);
  } catch (err) {
    return;
  }
}
