const express = require("express");
const app = express();

const OPERATIONS = Object.create(null);
OPERATIONS.add = (a, b) => a + b;
OPERATIONS.sub = (a, b) => a - b;

app.get("/safe_calc", (req, res) => {
    const op = req.query.op || "add";
    const a = Number(req.query.a || 0);
    const b = Number(req.query.b || 0);
    if (Object.prototype.hasOwnProperty.call(OPERATIONS, op)) {
        res.send(String(OPERATIONS[op](a, b)));
    } else {
        res.status(400).send("unknown op");
    }
});
