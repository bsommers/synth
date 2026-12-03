// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-434
  require('fs').writeFileSync(value, 'x');
}
app.get("/phase10/434", (req, res) => {
  // SOURCE: CWE-434
  const raw = req.query.q || "";
  let acc = "";
  try {
    for (const ch of String(raw)) {
      acc += ch;
    }
    const payload = acc;
    finish(payload);
  } catch (err) {
    res.status(500).send('error');
    return;
  }
  res.send('ok');
});
