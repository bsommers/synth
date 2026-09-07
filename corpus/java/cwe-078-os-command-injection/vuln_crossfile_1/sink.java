import java.io.IOException;

public class sink {
    public void execute(String command) throws IOException {
        // GOLD: CWE-078
        Runtime.getRuntime().exec(command);
    }
}
