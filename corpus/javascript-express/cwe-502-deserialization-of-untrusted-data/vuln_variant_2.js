const express = require("express");
const jsyaml = require("js-yaml");
const app = express();

app.post("/yaml", (req, res) => {
    const text = req.body;
    // GOLD: CWE-502
    const data = jsyaml.load(text);
    res.json(data);
});
