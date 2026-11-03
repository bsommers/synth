const ALLOWED_PARTNER_HOSTS = new Set(["api.example.com", "cdn.example.org"]);

export async function fetchPartnerMetadata(rawEndpoint: string): Promise<string> {
    const parsed = new URL(rawEndpoint);
    if (parsed.protocol !== "https:" || !ALLOWED_PARTNER_HOSTS.has(parsed.hostname)) {
        throw new Error("Outbound host not permitted");
    }
    if (parsed.port !== "" && parsed.port !== "443") {
        throw new Error("Non-standard port blocked");
    }
    const safeUrl = new URL(parsed.pathname, `https://${parsed.hostname}`);
    const response = await fetch(safeUrl.toString());
    return response.text();
}
