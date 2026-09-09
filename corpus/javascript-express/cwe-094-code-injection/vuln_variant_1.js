const express = require("express");
const app = express();

app.get("/calc", (req, res) => {
    const expr = req.query.expr || "1+1";
    // GOLD: CWE-094
    const val = eval(expr);
    res.send(String(val));
});
