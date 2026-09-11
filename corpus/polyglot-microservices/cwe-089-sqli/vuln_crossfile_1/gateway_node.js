// Ingress HTTP Gateway (Node.js)
const http = require('http');

function handleIngress(req, res, forwardClient) {
    const url = new URL(req.url, 'http://localhost');
    // SOURCE: CWE-089
    const orderId = url.searchParams.get("order_id");
    forwardClient.sendOrderQuery(orderId);
}
