const express = require("express");
const app = express();
app.use(express.urlencoded({ extended: true }));

app.post("/transfer", (req, res) => {
    const amount = req.body.amount;
    const recipient = req.body.to;
    // GOLD: CWE-352
    res.send(`transferred ${amount} to ${recipient}`);
});
