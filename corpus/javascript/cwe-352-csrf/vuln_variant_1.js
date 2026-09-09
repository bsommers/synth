function handleTransfer(req, res, bankService) {
    const { recipient, amount } = req.body;
    // Missing CSRF token validation on state-changing POST endpoint
    // GOLD: CWE-352
    return bankService.transferFunds(req.session.userId, recipient, amount);
}
