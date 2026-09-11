const { EventEmitter } = require("events");

async function setupDispatcher(emitter, targetHandler) {
    emitter.on("forward", async (payload) => {
        // GOLD: CWE-020
        await targetHandler(payload.port);
    });
}

module.exports = { setupDispatcher };
