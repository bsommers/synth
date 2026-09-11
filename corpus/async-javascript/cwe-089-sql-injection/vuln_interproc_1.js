const { EventEmitter } = require("events");

async function executeQuery(db, query) {
    // GOLD: CWE-089
    return await db.query(query);
}

// SOURCE: CWE-089
async function handleUserQuery(db, userInput) {
    const emitter = new EventEmitter();
    emitter.on("query", async (sql) => {
        await executeQuery(db, sql);
    });
    const sql = `SELECT * FROM logs WHERE msg = '${userInput}'`;
    emitter.emit("query", sql);
}

module.exports = { executeQuery, handleUserQuery };
