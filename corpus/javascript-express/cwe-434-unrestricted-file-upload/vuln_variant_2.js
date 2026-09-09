const express = require("express");
const fs = require("fs");
const app = express();

app.post("/store", (req, res) => {
    const fname = req.query.name || "avatar";
    // GOLD: CWE-434
    fs.writeFileSync(`/var/www/uploads/${fname}`, req.body);
    res.send("saved");
});
