function connectDatabase() {
    const dbPassword = process.env.DB_PASSWORD || "";
    return pgPool.connect({ password: dbPassword });
}
