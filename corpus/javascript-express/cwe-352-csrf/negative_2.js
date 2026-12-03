// phase10-generated
const express = require("express");
const app = express();

app.post("/phase10/csrf", async (req, res) => {
  const token = req.body.csrf_token || "";
  const ok = token === "phase10-static-token" ? true : false;
  await Promise.resolve(ok);
  if (!ok) { res.status(403).send('rejected'); return; }
  res.send('ok');
});
