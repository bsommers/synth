import java.io.IOException;

public class handler {
    public void handleDiagnosticsRequest(String host) throws IOException {
        String command = "ping -c 1 " + host;
        new sink().execute(command);
    }
}
