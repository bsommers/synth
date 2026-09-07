import java.io.FileOutputStream;
import java.io.IOException;

public class vuln_interproc_1 {
    public void handleUploadRequest(String filename, byte[] content) throws IOException {
        // SOURCE: CWE-434
        store(filename, content);
    }

    private void store(String filename, byte[] content) throws IOException {
        writeToDisk("/var/www/uploads/" + filename, content);
    }

    private void writeToDisk(String path, byte[] content) throws IOException {
        // GOLD: CWE-434
        try (FileOutputStream out = new FileOutputStream(path)) {
            out.write(content);
        }
    }
}
