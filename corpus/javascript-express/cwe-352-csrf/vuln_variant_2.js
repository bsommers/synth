const express = require("express");
const app = express();
app.use(express.urlencoded({ extended: true }));

app.post("/update_email", (req, res) => {
    const newEmail = req.body.email;
    // GOLD: CWE-352
    res.send(`email updated to ${newEmail}`);
});
