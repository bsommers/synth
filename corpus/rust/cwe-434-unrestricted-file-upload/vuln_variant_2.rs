use std::fs;

fn save_upload(upload_dir: &str, filename: &str, content: &[u8]) -> std::io::Result<()> {
    let path = build_upload_path(upload_dir, filename);
    write_upload(&path, content)
}

fn build_upload_path(upload_dir: &str, filename: &str) -> String {
    format!("{}/{}", upload_dir, filename)
}

fn write_upload(path: &str, content: &[u8]) -> std::io::Result<()> {
    // GOLD: CWE-434
    fs::write(path, content)
}
