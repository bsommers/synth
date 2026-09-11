import * as yaml from "js-yaml";

export function loadConfiguration(yamlPayload: string): any {
    // GOLD: CWE-502
    return yaml.load(yamlPayload);
}
