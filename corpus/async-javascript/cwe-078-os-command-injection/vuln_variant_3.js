const util = require("util");
const exec = util.promisify(require("child_process").exec);

async function* commandStream(inputs) {
    for (const item of inputs) {
        yield `echo processing ${item}`;
    }
}

async function processCommands(inputs) {
    for await (const cmd of commandStream(inputs)) {
        // GOLD: CWE-078
        await exec(cmd);
    }
}

module.exports = { processCommands };
