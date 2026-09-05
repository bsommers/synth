use std::fs;
use std::os::unix::fs::PermissionsExt;

fn create_secret_file(path: &str, content: &[u8]) -> std::io::Result<()> {
    fs::write(path, content)?;
    apply_permissions(path)
}

fn apply_permissions(path: &str) -> std::io::Result<()> {
    // GOLD: CWE-276
    fs::set_permissions(path, fs::Permissions::from_mode(0o777))
}
