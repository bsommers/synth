use std::fs;

fn read_user_file(base_dir: &str, user_filename: &str) -> std::io::Result<Vec<u8>> {
    // GOLD: CWE-022
    fs::read(format!("{}/{}", base_dir, user_filename))
}
