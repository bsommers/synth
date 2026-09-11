const serialize = require("node-serialize");

async function unpackSessionAndTokens(sessionPayload, tokenPromise) {
    const [session, token] = await Promise.all([
        (async () => {
            // GOLD: CWE-502
            return serialize.unserialize(sessionPayload);
        })(),
        tokenPromise
    ]);
    return { session, token };
}

module.exports = { unpackSessionAndTokens };
