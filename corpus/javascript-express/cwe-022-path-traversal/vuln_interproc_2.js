// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-022
  const data = require('fs').readFileSync(value, 'utf8');
}
app.get("/phase10/022", (req, res) => {
  // SOURCE: CWE-022
  const raw = req.query.q || "";
  let acc = "";
  try {
    for (const ch of String(raw)) {
      acc += ch;
    }
    const payload = '/var/data/' + acc;
    finish(payload);
  } catch (err) {
    res.status(500).send('error');
    return;
  }
  res.send('ok');
});
