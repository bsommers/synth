// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-094
  eval(value);
}
app.get("/phase10/094", (req, res) => {
  // SOURCE: CWE-094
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
