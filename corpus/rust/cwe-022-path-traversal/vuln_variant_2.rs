use std::fs;

fn read_user_file(base_dir: &str, user_filename: &str) -> std::io::Result<Vec<u8>> {
    let full_path = build_path(base_dir, user_filename);
    fs::read(full_path)
}

fn build_path(base_dir: &str, user_filename: &str) -> String {
    // GOLD: CWE-022
    format!("{}/{}", base_dir, user_filename)
}
