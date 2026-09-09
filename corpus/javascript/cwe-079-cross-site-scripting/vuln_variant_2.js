function sendGreeting(res, username) {
    const html = "<h1>Welcome, " + username + "!</h1>";
    // GOLD: CWE-079
    res.send(html);
}
