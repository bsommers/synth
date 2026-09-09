const { sendView } = require("./view");

function escapeHtml(text) {
    return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function handleProfile(res, userStatus) {
    const safeStatus = escapeHtml(userStatus);
    const html = "<div class='status'>" + safeStatus + "</div>";
    sendView(res, html);
}

module.exports = { handleProfile };
