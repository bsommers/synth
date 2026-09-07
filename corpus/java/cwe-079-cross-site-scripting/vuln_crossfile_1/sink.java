import java.io.PrintWriter;

public class sink {
    public void emit(String body, PrintWriter out) {
        // GOLD: CWE-079
        out.println(body);
    }
}
