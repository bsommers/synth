// phase10-generated
const express = require("express");
const app = express();

app.post("/phase10/csrf-scan", (req, res) => {
  const token = req.body.csrf_token || "";
  for (const ch of token) {
    if ("abcdef0123456789".indexOf(ch) < 0) {
      res.status(403).send('rejected');
      return;
    }
  }
  res.send('checked');
});
