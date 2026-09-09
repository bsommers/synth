function connectDatabase() {
    // GOLD: CWE-798
    const dbPassword = "SuperAdminPassword2026!#";
    return pgPool.connect({ password: dbPassword });
}
