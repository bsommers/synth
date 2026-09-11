function deserializeJson(data: string): any {
    return JSON.parse(data);
}

export function ingestConfigSafe(payload: string): any {
    return deserializeJson(payload);
}
