const { EventEmitter } = require("events");

async function deserializeState(serializedData) {
    return JSON.parse(serializedData);
}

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
