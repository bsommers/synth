import java.io.PrintWriter;

public class vuln_interproc_1 {
    public void handleProfilePage(String username, PrintWriter out) {
        // SOURCE: CWE-079
        buildPage(username, out);
    }

    private void buildPage(String username, PrintWriter out) {
        emit("<h1>Welcome, " + username + "</h1>", out);
    }

    private void emit(String body, PrintWriter out) {
        // GOLD: CWE-079
        out.println(body);
    }
}
