const { EventEmitter } = require("events");

async function executeQuery(db, query, params) {
    return await db.query(query, params);
}

async function handleUserQuery(db, userInput) {
    const emitter = new EventEmitter();
    emitter.on("query", async (data) => {
        await executeQuery(db, data.sql, data.params);
    });
    emitter.emit("query", {
        sql: "SELECT * FROM logs WHERE msg = $1",
        params: [userInput]
    });
}

module.exports = { executeQuery, handleUserQuery };
