// phase10-generated
const express = require("express");
const app = express();

app.get("/phase10/allow/089", async (req, res) => {
  const raw = req.query.q || "";
  const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";
  await Promise.resolve(chosen);
  const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };
  db.query('SELECT * FROM t WHERE n = ?', chosen);
  res.send('ok');
});
