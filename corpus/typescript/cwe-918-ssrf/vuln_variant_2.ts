import axios from "axios";

export async function proxyRequest(targetEndpoint: string): Promise<any> {
    // GOLD: CWE-918
    return await axios.get(targetEndpoint);
}
