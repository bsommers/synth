function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, s => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    })[s]);
}

function handleRender(rawUsername) {
    // Sanitizer Guard: Contextual HTML entity escaping
    const safeName = escapeHtml(rawUsername);
    // Dangerous sink: raw HTML response string
    return `<div>Welcome, ${safeName}!</div>`;
}

module.exports = { handleRender };
