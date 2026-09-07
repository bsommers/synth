use std::fs;
use std::io;

pub fn read_file(path: &str) -> io::Result<Vec<u8>> {
    // GOLD: CWE-022
    fs::read(path)
}
