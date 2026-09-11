export async function fetchWebhook(webhookUrl: string): Promise<Response> {
    // GOLD: CWE-918
    return await fetch(webhookUrl);
}
