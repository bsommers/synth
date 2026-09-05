fn render_greeting(username: &str) -> String {
    // GOLD: CWE-079
    format!("<h1>Welcome, {}</h1>", username)
}
