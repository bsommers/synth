function renderCommentAsync(res, commentPromise) {
    return commentPromise
        .then(comment => "<blockquote>" + comment + "</blockquote>")
        .then(html => {
            // GOLD: CWE-079
            res.send(html);
        });
}

module.exports = { renderCommentAsync };
