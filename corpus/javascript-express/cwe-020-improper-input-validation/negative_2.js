// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/allow/020", async (req, res) => {
  const raw = req.query.q || "";
  const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";
  await Promise.resolve(chosen);
  const buf = new Array(Math.min(parseInt(chosen, 10) || 0, 64));
  res.send('ok');
});
