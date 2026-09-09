const express = require("express");
const app = express();

function unpackData(rawJson) {
    return JSON.parse(rawJson);
}

function decodeAndParse(text) {
    if (!text.startsWith("{")) {
        throw new Error("not json");
    }
    return unpackData(text);
}

app.get("/safe_pickle", (req, res) => {
    try {
        res.json(decodeAndParse(req.query.data || "{}"));
    } catch (e) {
        res.status(400).send("invalid");
    }
});
