// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/charset/079", (req, res) => {
  const raw = req.query.q || "";
  for (const ch of raw) {
    if ("0123456789.".indexOf(ch) < 0) {
      res.status(400).send('rejected');
      return;
    }
  }
  res.send('checked');
});
