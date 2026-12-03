// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/allow/022", async (req, res) => {
  const raw = req.query.q || "";
  const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";
  await Promise.resolve(chosen);
  const data = require('fs').readFileSync('/var/data/' + require('path').basename(chosen), 'utf8');
  res.send('ok');
});
