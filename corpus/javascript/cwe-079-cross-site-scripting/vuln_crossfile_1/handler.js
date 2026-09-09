const { sendView } = require("./view");

// SOURCE: CWE-079
function handleProfile(res, userStatus) {
    const html = "<div class='status'>" + userStatus + "</div>";
    sendView(res, html);
}

module.exports = { handleProfile };
