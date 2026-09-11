async function sendHttpRequestSafe(url: string): Promise<Response> {
    return await fetch(url);
}

export async function handleWebhookEventSafe(destinationUrl: string): Promise<Response> {
    const url = new URL(destinationUrl);
    if (url.hostname === "trusted-api.internal") {
        return await sendHttpRequestSafe(destinationUrl);
    }
    throw new Error("Invalid host");
}
