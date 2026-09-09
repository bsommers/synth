function escapeHtml(str) {
    return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

function sendGreeting(res, username) {
    // Prototype / template discipline: safe escaping before response
    const safeName = escapeHtml(username);
    const html = "<h1>Welcome, " + safeName + "!</h1>";
    res.send(html);
}
