// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  // GOLD: CWE-079
  const page = value;
}
app.get("/phase10/079", (req, res) => {
  // SOURCE: CWE-079
  const raw = req.query.q || "";
  let acc = "";
  try {
    for (const ch of String(raw)) {
      acc += ch;
    }
    const payload = '<div>' + acc + '</div>';
    finish(payload);
  } catch (err) {
    res.status(500).send('error');
    return;
  }
  res.send('ok');
});
