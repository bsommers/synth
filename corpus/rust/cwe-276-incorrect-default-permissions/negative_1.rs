use std::fs;
use std::os::unix::fs::PermissionsExt;

fn create_secret_file(path: &str, content: &[u8]) -> std::io::Result<()> {
    fs::write(path, content)?;
    fs::set_permissions(path, fs::Permissions::from_mode(0o600))
}
