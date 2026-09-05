use std::fs;
use std::path::Path;

fn read_user_file(base_dir: &str, user_filename: &str) -> std::io::Result<Vec<u8>> {
    let base = Path::new(base_dir).canonicalize()?;
    let full = base.join(user_filename).canonicalize()?;
    if !full.starts_with(&base) {
        return Err(std::io::Error::new(
            std::io::ErrorKind::PermissionDenied,
            "path traversal attempt blocked",
        ));
    }
    fs::read(full)
}
