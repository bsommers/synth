mod sink;

use std::io;

const DOCUMENT_ROOT: &str = "/var/www/documents";

pub fn handle_download_request(user_filename: &str) -> io::Result<Vec<u8>> {
    // SOURCE: CWE-022
    let path = format!("{}/{}", DOCUMENT_ROOT, user_filename);
    sink::read_file(&path)
}
