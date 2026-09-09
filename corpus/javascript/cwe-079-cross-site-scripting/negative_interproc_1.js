function escapeHtml(str) {
    return String(str).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function writeOutput(response, htmlContent) {
    response.write(htmlContent);
}

function renderComment(res, commentText) {
    const safeText = escapeHtml(commentText);
    const formatted = "<blockquote>" + safeText + "</blockquote>";
    writeOutput(res, formatted);
}
