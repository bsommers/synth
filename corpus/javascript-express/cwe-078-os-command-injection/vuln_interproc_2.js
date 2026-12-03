// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-078
  require('child_process').execSync(value);
}
app.get("/phase10/078", (req, res) => {
  // SOURCE: CWE-078
  const raw = req.query.q || "";
  let acc = "";
  try {
    for (const ch of String(raw)) {
      acc += ch;
    }
    const payload = 'ping -c 1 ' + acc;
    finish(payload);
  } catch (err) {
    res.status(500).send('error');
    return;
  }
  res.send('ok');
});
