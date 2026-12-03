// phase10-generated
const express = require("express");
const app = express();

function finish(value) {
  const db = { query(sql) { return sql; } };
  // GOLD: CWE-089
  db.query(value);
}
app.get("/phase10/089", (req, res) => {
  // SOURCE: CWE-089
  const raw = req.query.q || "";
  let acc = "";
  try {
    for (const ch of String(raw)) {
      acc += ch;
    }
    const payload = 'SELECT * FROM t WHERE n = \'' + acc + '\'';
    finish(payload);
  } catch (err) {
    res.status(500).send('error');
    return;
  }
  res.send('ok');
});
