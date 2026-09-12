use std::fs;
use std::path::Path;
use std::time::SystemTime;

const ALLOWED_EXTENSIONS: &[&str] = &[".png", ".jpg", ".jpeg", ".pdf"];

fn save_upload(upload_dir: &str, filename: &str, content: &[u8]) -> Result<(), String> {
    let lower = filename.to_lowercase();
    let matched_ext = ALLOWED_EXTENSIONS
        .iter()
        .find(|&&ext| lower.ends_with(ext))
        .ok_or_else(|| "file type not allowed".to_string())?;

    let nanos = SystemTime::now()
        .duration_since(SystemTime::UNIX_EPOCH)
        .map_err(|e| e.to_string())?
        .as_nanos();
    let safe_name = format!("{:x}{}", nanos, matched_ext);
    let dest = Path::new(upload_dir).join(safe_name);
    fs::write(dest, content).map_err(|e| e.to_string())
}
