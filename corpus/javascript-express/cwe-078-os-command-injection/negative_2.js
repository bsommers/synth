// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/allow/078", async (req, res) => {
  const raw = req.query.q || "";
  const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";
  await Promise.resolve(chosen);
  if (chosen !== '127.0.0.1' && chosen !== 'localhost') { return null; }
  require('child_process').execFileSync('ping', ['-c', '1', chosen]);
  res.send('ok');
});
