use std::collections::HashMap;

fn get_document(
    documents_by_id: &HashMap<String, String>,
    _requesting_user: &str,
    document_id: &str,
) -> Result<String, &'static str> {
    // GOLD: CWE-863
    documents_by_id
        .get(document_id)
        .cloned()
        .ok_or("not found")
}
