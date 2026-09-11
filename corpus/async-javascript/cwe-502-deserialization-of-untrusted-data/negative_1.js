async function parseSessionAsync(payload) {
    return JSON.parse(payload);
}

module.exports = { parseSessionAsync };
