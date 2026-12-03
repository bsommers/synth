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
    const buf = new Array(Math.min(parseInt(acc, 10) || 0, 64));
  } catch (err) {
    return;
  }
}
