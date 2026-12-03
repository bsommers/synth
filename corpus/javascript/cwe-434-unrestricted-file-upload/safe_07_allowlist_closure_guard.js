// phase10-generated
function handle(req) {
  const raw = req.query.q || "";
  const run = (value) => {
    require('fs').writeFileSync('/var/uploads/' + require('path').basename(value), 'x');
  };
  const apply = (fn, value) => fn(value);
  apply(run, raw);
}
