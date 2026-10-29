class BlacklistXssSafe {
    String renderGreeting(String displayName) {
        String escaped = displayName
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;")
                .replace("'", "&#x27;");
        return "<div class=\"greeting\">Hello, " + escaped + "</div>";
    }
}
