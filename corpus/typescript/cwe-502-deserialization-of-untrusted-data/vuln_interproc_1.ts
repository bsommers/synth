import * as yaml from "js-yaml";

function deserializeYaml(data: string): any {
    // GOLD: CWE-502
    return yaml.load(data);
}

export function ingestConfig(untrustedPayload: string): any {
    // SOURCE: CWE-502
    return deserializeYaml(untrustedPayload);
}
