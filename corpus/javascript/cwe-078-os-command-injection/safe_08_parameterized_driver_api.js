// phase10-generated
async function handle(req) {
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    require('child_process').execFileSync('ping', ['-c', '1', '127.0.0.1']);
  } catch (err) {
    return;
  }
}
