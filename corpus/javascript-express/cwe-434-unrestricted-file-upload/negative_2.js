// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/allow/434", async (req, res) => {
  const raw = req.query.q || "";
  const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";
  await Promise.resolve(chosen);
  require('fs').writeFileSync('/var/uploads/' + require('path').basename(chosen), 'x');
  res.send('ok');
});
