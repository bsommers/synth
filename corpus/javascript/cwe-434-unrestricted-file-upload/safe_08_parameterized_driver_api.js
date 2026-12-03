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
    require('fs').appendFileSync('/var/uploads/' + require('path').basename(acc), 'x');
  } catch (err) {
    return;
  }
}
