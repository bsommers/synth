fn render_greeting(username: &str) -> String {
    let escaped = escape_html(username);
    format!("<h1>Welcome, {}</h1>", escaped)
}

fn escape_html(input: &str) -> String {
    input
        .replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;")
        .replace('"', "&quot;")
        .replace('\'', "&#x27;")
}
