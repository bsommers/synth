function getDocument(req, res, db) {
    const docId = req.params.id;
    const doc = db.documents.findById(docId);
    if (!doc || doc.ownerId !== req.user.id) {
        res.status(403).send("Forbidden");
        return null;
    }
    return doc;
}
