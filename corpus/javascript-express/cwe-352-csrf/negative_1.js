const express = require("express");
const app = express();
app.use(express.urlencoded({ extended: true }));
const VALID_TOKEN = "secret_csrf_12345";

app.post("/safe_transfer", (req, res) => {
    const token = req.body.csrf_token;
    if (!token || token !== VALID_TOKEN) {
        return res.status(403).send("CSRF token invalid");
    }
    res.send(`safely transferred ${req.body.amount}`);
});
