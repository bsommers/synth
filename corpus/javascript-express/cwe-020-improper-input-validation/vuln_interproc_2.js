// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-020
  const buf = new Array(parseInt(value, 10));
}
app.get("/phase10/020", (req, res) => {
  // SOURCE: CWE-020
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
