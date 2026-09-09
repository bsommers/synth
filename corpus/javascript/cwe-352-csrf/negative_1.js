function handleTransfer(req, res, bankService) {
    const clientToken = req.headers["x-csrf-token"];
    if (!clientToken || clientToken !== req.session.csrfSecret) {
        res.status(403).send("Invalid CSRF token");
        return;
    }
    const { recipient, amount } = req.body;
    return bankService.transferFunds(req.session.userId, recipient, amount);
}
