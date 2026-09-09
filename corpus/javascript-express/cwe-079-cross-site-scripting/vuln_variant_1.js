const express = require("express");
const app = express();

app.get("/greet", (req, res) => {
    const name = req.query.name || "Guest";
    // GOLD: CWE-079
    res.send(`<h1>Hello ${name}</h1>`);
});
