fn emit(out: &mut String, body: &str) {
    out.push_str(body);
}

fn escape_html(input: &str) -> String {
    input
        .replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;")
        .replace('"', "&quot;")
        .replace('\'', "&#x27;")
}

/// Sanitizer lives here, one hop before the sink: markup is neutralized before composition.
fn escape_and_build(out: &mut String, username: &str) {
    let safe_name = escape_html(username);
    emit(out, &format!("<h1>Welcome, {}</h1>", safe_name));
}

pub fn handle_profile_page(out: &mut String, username: &str) {
    escape_and_build(out, username);
}
