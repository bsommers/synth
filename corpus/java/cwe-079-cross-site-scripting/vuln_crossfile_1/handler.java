import java.io.PrintWriter;

public class handler {
    public void handleProfilePage(String username, PrintWriter out) {
        // SOURCE: CWE-079
        String body = "<h1>Welcome, " + username + "</h1>";
        new sink().emit(body, out);
    }
}
