import java.io.IOException;
import java.util.regex.Pattern;

public class negative_interproc_1 {
    private static final Pattern HOST = Pattern.compile("^[A-Za-z0-9.-]+$");

    public void handleDiagnosticsRequest(String host) throws IOException {
        validateAndPing(host);
    }

    // Sanitizer lives here, one hop before the sink: a host carrying shell metacharacters is
    // rejected, so only an ordinary hostname reaches the argument vector.
    private void validateAndPing(String host) throws IOException {
        if (!HOST.matcher(host).matches()) {
            throw new IllegalArgumentException("invalid host");
        }
        runPing(host);
    }

    private void runPing(String host) throws IOException {
        Runtime.getRuntime().exec(new String[] {"ping", "-c", "1", host});
    }
}
