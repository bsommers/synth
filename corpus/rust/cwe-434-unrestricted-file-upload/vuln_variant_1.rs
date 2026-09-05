use std::fs;

fn save_upload(upload_dir: &str, filename: &str, content: &[u8]) -> std::io::Result<()> {
    // GOLD: CWE-434
    fs::write(format!("{}/{}", upload_dir, filename), content)
}
