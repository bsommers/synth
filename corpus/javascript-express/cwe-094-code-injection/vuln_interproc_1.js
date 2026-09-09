const express = require("express");
const app = express();

function runEvaluator(codeString) {
    // GOLD: CWE-094
    return eval(codeString);
}

app.get("/interproc_eval", (req, res) => {
    // SOURCE: CWE-094
    const expression = req.query.expression || "2*2";
    res.send(String(runEvaluator(expression)));
});
