import java.io.IOException;
import java.io.InputStream;
import java.net.URI;
import java.util.Set;

public class negative_interproc_1 {
    private static final Set<String> ALLOWED_HOSTS =
            Set.of("images.example.com", "cdn.example.com");

    public InputStream handlePreviewRequest(String userSuppliedUrl) throws IOException {
        return checkAndFetch(userSuppliedUrl);
    }

    // Sanitizer lives here, one hop before the sink: a host outside the allowlist never reaches it.
    private InputStream checkAndFetch(String target) throws IOException {
        if (!ALLOWED_HOSTS.contains(URI.create(target).getHost())) {
            throw new SecurityException("host not permitted");
        }
        return fetch(target);
    }

    private InputStream fetch(String url) throws IOException {
        return URI.create(url).toURL().openStream();
    }
}
