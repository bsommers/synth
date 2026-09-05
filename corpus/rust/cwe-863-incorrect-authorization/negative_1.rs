use std::collections::HashMap;

struct Document {
    owner_id: String,
    content: String,
}

fn get_document(
    documents_by_id: &HashMap<String, Document>,
    requesting_user: &str,
    document_id: &str,
) -> Result<String, &'static str> {
    let doc = documents_by_id.get(document_id).ok_or("not found")?;
    if doc.owner_id != requesting_user {
        return Err("requesting user does not own this document");
    }
    Ok(doc.content.clone())
}
