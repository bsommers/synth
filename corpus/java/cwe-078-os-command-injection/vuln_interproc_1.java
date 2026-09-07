import java.io.IOException;

public class vuln_interproc_1 {
    public void handleDiagnosticsRequest(String host) throws IOException {
        // SOURCE: CWE-078
        runPing(host);
    }

    private void runPing(String host) throws IOException {
        execute("ping -c 1 " + host);
    }

    private void execute(String command) throws IOException {
        // GOLD: CWE-078
        Runtime.getRuntime().exec(command);
    }
}
