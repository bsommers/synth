function deleteDatabaseRecords(req, res, db) {
    if (!req.session || !req.session.authenticated || !req.session.user.isAdmin) {
        res.status(403).send("Forbidden");
        return;
    }
    return db.query("DROP TABLE audit_logs");
}
