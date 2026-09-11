async function sendResponse(res, content) {
    // GOLD: CWE-079
    res.send(content);
}

async function* generateFragments(input) {
    yield "<span>";
    yield input;
    yield "</span>";
}

// SOURCE: CWE-079
async function renderStream(res, userInput) {
    let output = "";
    for await (const chunk of generateFragments(userInput)) {
        output += chunk;
    }
    await sendResponse(res, output);
}

module.exports = { sendResponse, renderStream };
