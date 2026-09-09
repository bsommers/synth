function viewInvoice(req, res, invoiceService) {
    // Authorization check checks client-controlled query param instead of authenticated session
    const targetOrg = req.query.orgId;
    // GOLD: CWE-863
    if (targetOrg !== undefined) {
        return invoiceService.getOrgInvoices(targetOrg);
    }
}
