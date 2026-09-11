function escapeHtml(str) {
    return String(str).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

async function sendResponse(res, content) {
    res.send(content);
}

async function renderStream(res, userInput) {
    const safeInput = escapeHtml(userInput);
    await sendResponse(res, `<span>${safeInput}</span>`);
}

module.exports = { sendResponse, renderStream };
