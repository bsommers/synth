const express = require("express");
const path = require("path");
const fs = require("fs");
const app = express();
const ALLOWED = new Set(["doc.pdf", "report.csv"]);

app.get("/safe_read", (req, res) => {
    const fname = path.basename(req.query.file || "");
    if (ALLOWED.has(fname)) {
        res.send(fs.readFileSync(path.join("/var/data", fname), "utf-8"));
    } else {
        res.status(403).send("forbidden");
    }
});
