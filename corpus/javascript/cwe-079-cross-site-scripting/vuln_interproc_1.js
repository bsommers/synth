function writeOutput(response, htmlContent) {
    // GOLD: CWE-079
    response.write(htmlContent);
}

// SOURCE: CWE-079
function renderComment(res, commentText) {
    const formatted = "<blockquote>" + commentText + "</blockquote>";
    writeOutput(res, formatted);
}
