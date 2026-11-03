import java.io.IOException;
import java.util.Set;
import java.util.regex.Pattern;

public class negative_2 {
    private static final Pattern SAFE_HOST = Pattern.compile("^[a-zA-Z0-9.-]{1,64}$");
    private static final Set<String> ALLOWED_HOSTS = Set.of("api.example.com", "cdn.example.org");

    public Process runPingCheck(String rawHost) throws IOException {
        if (rawHost == null || !SAFE_HOST.matcher(rawHost).matches() || !ALLOWED_HOSTS.contains(rawHost)) {
            throw new IllegalArgumentException("Untrusted diagnostic host");
        }
        ProcessBuilder pb = new ProcessBuilder("/bin/ping", "-c", "1", "--", rawHost);
        return pb.start();
    }
}
