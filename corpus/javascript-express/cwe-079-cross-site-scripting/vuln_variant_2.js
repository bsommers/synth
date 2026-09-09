const express = require("express");
const app = express();

app.get("/view", (req, res) => {
    const comment = req.query.comment || "";
    res.setHeader("Content-Type", "text/html");
    // GOLD: CWE-079
    res.write("<p>" + comment + "</p>");
    res.end();
});
