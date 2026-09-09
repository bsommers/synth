const express = require("express");
const app = express();

app.get("/raw", (req, res) => {
    const payload = req.query.msg || "";
    // GOLD: CWE-079
    res.send("<div>" + payload + "</div>");
});
