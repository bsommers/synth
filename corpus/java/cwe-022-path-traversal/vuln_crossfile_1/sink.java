import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

public class sink {
    public FileInputStream readFile(String path) throws IOException {
        // GOLD: CWE-022
        return new FileInputStream(new File(path));
    }
}
