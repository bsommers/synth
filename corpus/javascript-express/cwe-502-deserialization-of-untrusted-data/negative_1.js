const express = require("express");
const app = express();

app.post("/safe_json", (req, res) => {
    const data = JSON.parse(req.body);
    res.json(data);
});
