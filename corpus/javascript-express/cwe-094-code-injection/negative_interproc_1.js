const express = require("express");
const app = express();

function runEvaluator(parsedNum) {
    return parsedNum * 2;
}

function parseAndEval(rawInput) {
    const n = Number(rawInput);
    if (isNaN(n)) throw new Error("not a number");
    return runEvaluator(n);
}

app.get("/safe_eval", (req, res) => {
    try {
        res.send(String(parseAndEval(req.query.expression || "42")));
    } catch (e) {
        res.status(400).send("error");
    }
});
