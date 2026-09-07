use std::fs;
use std::io;
use std::path::Path;

fn read_file(path: &Path) -> io::Result<Vec<u8>> {
    fs::read(path)
}

/// Sanitizer lives here, one hop before the sink: any directory component is discarded, so the
/// path handed onward can only name a file directly inside the document root.
fn strip_and_read(user_filename: &str) -> io::Result<Vec<u8>> {
    let safe_name = Path::new(user_filename)
        .file_name()
        .ok_or_else(|| io::Error::new(io::ErrorKind::InvalidInput, "invalid filename"))?;
    read_file(&Path::new("/var/www/documents").join(safe_name))
}

pub fn handle_download_request(user_filename: &str) -> io::Result<Vec<u8>> {
    strip_and_read(user_filename)
}
