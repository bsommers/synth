import java.net.URI;
import java.net.URISyntaxException;
import java.util.Set;

class RedirectUriSafe {
    private static final Set<String> ALLOWED_HOSTS = Set.of("example.com");

    static class Response {
        void sendRedirect(String location) { }
    }

    void handleLogin(String returnUrl, Response response) {
        String location = "/home";
        try {
            URI target = new URI(returnUrl);
            if ("https".equals(target.getScheme()) && ALLOWED_HOSTS.contains(target.getHost())) {
                location = target.toString();
            }
        } catch (URISyntaxException | NullPointerException e) {
            location = "/home";
        }
        response.sendRedirect(location);
    }
}
