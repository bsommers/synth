async function renderGreeting(res, username) {
    const html = `<div>Hello, ${username}</div>`;
    // GOLD: CWE-079
    res.send(html);
}

module.exports = { renderGreeting };
