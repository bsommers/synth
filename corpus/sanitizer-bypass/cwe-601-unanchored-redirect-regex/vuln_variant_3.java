import java.util.regex.Pattern;

class RedirectRegexVuln {
    private static final Pattern ALLOWED = Pattern.compile("^https://example.com");

    static class Response {
        void sendRedirect(String location) { }
    }

    void handleLogin(String returnUrl, Response response) {
        if (returnUrl != null && ALLOWED.matcher(returnUrl).lookingAt()) {
            // GOLD: CWE-601
            response.sendRedirect(returnUrl);
        } else {
            response.sendRedirect("/home");
        }
    }
}
