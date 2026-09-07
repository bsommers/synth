use std::fs;
use std::io;

fn read_file(path: &str) -> io::Result<Vec<u8>> {
    // GOLD: CWE-022
    fs::read(path)
}

fn resolve_and_read(base_dir: &str, user_filename: &str) -> io::Result<Vec<u8>> {
    read_file(&format!("{}/{}", base_dir, user_filename))
}

pub fn handle_download_request(user_filename: &str) -> io::Result<Vec<u8>> {
    // SOURCE: CWE-022
    resolve_and_read("/var/www/documents", user_filename)
}
