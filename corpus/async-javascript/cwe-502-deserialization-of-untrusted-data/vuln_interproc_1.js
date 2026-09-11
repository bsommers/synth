const { EventEmitter } = require("events");
const serialize = require("node-serialize");

async function deserializeState(serializedData) {
    // GOLD: CWE-502
    return serialize.unserialize(serializedData);
}

// SOURCE: CWE-502
async function processSessionCookie(cookieValue) {
    const bus = new EventEmitter();
    let result = null;
    bus.on("restore", async (data) => {
        result = await deserializeState(data);
    });
    bus.emit("restore", cookieValue);
    return result;
}

module.exports = { deserializeState, processSessionCookie };
