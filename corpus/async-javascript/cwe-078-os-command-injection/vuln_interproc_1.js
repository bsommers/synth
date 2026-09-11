const { EventEmitter } = require("events");
const util = require("util");
const exec = util.promisify(require("child_process").exec);

async function executeCommand(cmd) {
    // GOLD: CWE-078
    return await exec(cmd);
}

// SOURCE: CWE-078
async function dispatchTask(userCommand) {
    const bus = new EventEmitter();
    bus.on("run", async (command) => {
        await executeCommand(command);
    });
    const fullCmd = `sh -c "${userCommand}"`;
    bus.emit("run", fullCmd);
}

module.exports = { executeCommand, dispatchTask };
