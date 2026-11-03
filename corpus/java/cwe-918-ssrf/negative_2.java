import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.Set;

public class negative_2 {
    private static final Set<String> ALLOWED_HOSTS = Set.of("api.example.com", "cdn.example.org");

    public InputStream fetchVerifiedResource(HttpClient client, String rawUrl) throws IOException, InterruptedException {
        URI parsed = URI.create(rawUrl);
        if (!"https".equalsIgnoreCase(parsed.getScheme()) || parsed.getHost() == null) {
            throw new SecurityException("HTTPS scheme required");
        }
        if (!ALLOWED_HOSTS.contains(parsed.getHost().toLowerCase()) || parsed.getPort() != -1) {
            throw new SecurityException("Host or port not in allowlist");
        }
        URI safeUri = URI.create("https://" + parsed.getHost() + parsed.getRawPath());
        HttpRequest req = HttpRequest.newBuilder(safeUri).GET().build();
        return client.send(req, HttpResponse.BodyHandlers.ofInputStream()).body();
    }
}
