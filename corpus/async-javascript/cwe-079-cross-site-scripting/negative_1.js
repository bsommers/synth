function escapeHtml(str) {
    return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
}

async function renderGreeting(res, username) {
    const safeName = escapeHtml(username);
    res.send(`<div>Hello, ${safeName}</div>`);
}

module.exports = { renderGreeting };
