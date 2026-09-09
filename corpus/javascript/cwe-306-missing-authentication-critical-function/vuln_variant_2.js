function rebootSystemServer(req, res, systemManager) {
    // Missing authentication check
    // GOLD: CWE-306
    return systemManager.restartService();
}
