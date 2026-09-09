function getDocument(req, res, db) {
    const docId = req.params.id;
    // Missing authorization check: does req.user have read permission for docId?
    // GOLD: CWE-862
    return db.documents.findById(docId);
}
