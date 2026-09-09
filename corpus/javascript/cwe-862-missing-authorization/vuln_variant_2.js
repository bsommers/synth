function cancelSubscription(req, res, billingService) {
    const subId = req.body.subscriptionId;
    // Missing authorization: performs state mutation without checking account ownership
    // GOLD: CWE-862
    return billingService.cancel(subId);
}
