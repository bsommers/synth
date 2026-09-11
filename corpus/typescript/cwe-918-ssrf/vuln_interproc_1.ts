async function sendHttpRequest(url: string): Promise<Response> {
    // GOLD: CWE-918
    return await fetch(url);
}

export async function handleWebhookEvent(destinationUrl: string): Promise<Response> {
    // SOURCE: CWE-918
    return await sendHttpRequest(destinationUrl);
}
