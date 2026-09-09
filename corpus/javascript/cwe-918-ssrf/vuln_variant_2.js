const http = require("http");

function proxyRequest(clientUrl, callback) {
    // GOLD: CWE-918
    http.get(clientUrl, (res) => {
        callback(res.statusCode);
    });
}
