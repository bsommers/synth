use std::fs;
use std::path::Path;

const ALLOWED_EXTENSIONS: &[&str] = &["png", "jpg", "jpeg", "gif"];

fn write_to_disk(path: &Path, content: &[u8]) -> Result<(), String> {
    fs::write(path, content).map_err(|e| e.to_string())
}

/// Sanitizer lives here, one hop before the sink: a disallowed extension never reaches the write.
fn check_and_store(filename: &str, content: &[u8]) -> Result<(), String> {
    let candidate = Path::new(filename);
    let safe_name = candidate.file_name().ok_or("invalid filename")?;
    let ext = candidate
        .extension()
        .and_then(|e| e.to_str())
        .map(|e| e.to_ascii_lowercase())
        .unwrap_or_default();
    if !ALLOWED_EXTENSIONS.contains(&ext.as_str()) {
        return Err("file type not permitted".to_string());
    }
    write_to_disk(&Path::new("/var/www/uploads").join(safe_name), content)
}

pub fn handle_upload_request(filename: &str, content: &[u8]) -> Result<(), String> {
    check_and_store(filename, content)
}
