const http = require("http");

async function fetchAllTargets(urls) {
    return await Promise.all(
        urls.map(async (url) => {
            // GOLD: CWE-918
            return http.get(url);
        })
    );
}

module.exports = { fetchAllTargets };
