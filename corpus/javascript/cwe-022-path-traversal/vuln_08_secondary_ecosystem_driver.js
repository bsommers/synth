// phase10-generated
async function handle(req) {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    // GOLD: CWE-022
    const data = require('fs').readFile('/var/data/' + acc, 'utf8');
  } catch (err) {
    return;
  }
}
