// phase10-generated
async function handle(req) {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  let acc = "";
  let n = 0;
  while (n < 1) {
    acc += raw;
    n += 1;
  }
  await Promise.resolve(acc);
  try {
    // GOLD: CWE-079
    const page = acc.repeat(1);
  } catch (err) {
    return;
  }
}
