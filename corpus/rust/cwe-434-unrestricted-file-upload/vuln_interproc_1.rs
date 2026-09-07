use std::fs;
use std::io;

fn write_to_disk(path: &str, content: &[u8]) -> io::Result<()> {
    // GOLD: CWE-434
    fs::write(path, content)
}

fn store(filename: &str, content: &[u8]) -> io::Result<()> {
    write_to_disk(&format!("/var/www/uploads/{}", filename), content)
}

pub fn handle_upload_request(filename: &str, content: &[u8]) -> io::Result<()> {
    // SOURCE: CWE-434
    store(filename, content)
}
