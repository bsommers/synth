fn emit(out: &mut String, body: &str) {
    // GOLD: CWE-079
    out.push_str(body);
}

fn build_page(out: &mut String, username: &str) {
    emit(out, &format!("<h1>Welcome, {}</h1>", username));
}

pub fn handle_profile_page(out: &mut String, username: &str) {
    // SOURCE: CWE-079
    build_page(out, username);
}
