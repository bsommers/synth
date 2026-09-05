fn render_greeting(username: &str) -> String {
    build_greeting_html(username)
}

fn build_greeting_html(username: &str) -> String {
    // GOLD: CWE-079
    format!("<h1>Welcome, {}</h1>", username)
}
