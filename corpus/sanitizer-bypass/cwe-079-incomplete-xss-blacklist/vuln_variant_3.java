class BlacklistXssVuln {
    String renderGreeting(String displayName) {
        String cleaned = displayName.replace("<script>", "");
        // GOLD: CWE-079
        return "<div class=\"greeting\">Hello, " + cleaned + "</div>";
    }
}
