import java.io.PrintWriter;

public class negative_interproc_1 {
    public void handleProfilePage(String username, PrintWriter out) {
        escapeAndBuild(username, out);
    }

    // Sanitizer lives here, one hop before the sink: markup is neutralized before composition.
    private void escapeAndBuild(String username, PrintWriter out) {
        String safeName = escapeHtml(username);
        emit("<h1>Welcome, " + safeName + "</h1>", out);
    }

    private void emit(String body, PrintWriter out) {
        out.println(body);
    }

    private static String escapeHtml(String input) {
        return input.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;")
                .replace("'", "&#x27;");
    }
}
