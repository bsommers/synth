const express = require("express");
const app = express();

app.get("/exec", (req, res) => {
    const code = req.query.code || "";
    // GOLD: CWE-094
    const fn = new Function(code);
    res.send(String(fn()));
});
