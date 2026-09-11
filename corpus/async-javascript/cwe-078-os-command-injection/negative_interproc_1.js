const { EventEmitter } = require("events");
const util = require("util");
const execFile = util.promisify(require("child_process").execFile);

async function executeCommand(binary, args) {
    return await execFile(binary, args);
}

async function dispatchTask(userArg) {
    const bus = new EventEmitter();
    bus.on("run", async (data) => {
        await executeCommand(data.bin, data.args);
    });
    bus.emit("run", { bin: "ls", args: ["-l", userArg] });
}

module.exports = { executeCommand, dispatchTask };
