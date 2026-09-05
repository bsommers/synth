use std::fs;

const ALLOWED_EXTENSIONS: &[&str] = &[".png", ".jpg", ".jpeg", ".pdf"];

fn save_upload(upload_dir: &str, filename: &str, content: &[u8]) -> Result<(), String> {
    let lower = filename.to_lowercase();
    if !ALLOWED_EXTENSIONS.iter().any(|ext| lower.ends_with(ext)) {
        return Err("file type not allowed".to_string());
    }
    fs::write(format!("{}/{}", upload_dir, filename), content).map_err(|e| e.to_string())
}
