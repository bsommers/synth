fn render_greeting(username: &str) -> String {
    // GOLD: CWE-079
    "<h1>Welcome, ".to_string() + username + "</h1>"
}
