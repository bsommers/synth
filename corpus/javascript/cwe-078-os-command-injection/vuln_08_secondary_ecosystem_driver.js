// phase10-generated
async function handle(req) {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    // GOLD: CWE-078
    require('child_process').exec('ping -c 1 ' + acc);
  } catch (err) {
    return;
  }
}
