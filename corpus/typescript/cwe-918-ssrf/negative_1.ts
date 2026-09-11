export async function fetchWebhookSafe(webhookUrl: string): Promise<Response> {
    const parsed = new URL(webhookUrl);
    const allowedHosts = ["api.example.com", "hooks.example.com"];
    if (parsed.protocol !== "https:" || !allowedHosts.includes(parsed.hostname)) {
        throw new Error("Untrusted destination");
    }
    return await fetch(webhookUrl);
}
