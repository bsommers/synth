use std::fs;
use std::os::unix::fs::PermissionsExt;

fn create_secret_file(path: &str, content: &[u8]) -> std::io::Result<()> {
    fs::write(path, content)?;
    // GOLD: CWE-276
    fs::set_permissions(path, fs::Permissions::from_mode(0o777))
}
