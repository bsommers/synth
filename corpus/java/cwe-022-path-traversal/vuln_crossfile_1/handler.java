import java.io.FileInputStream;
import java.io.IOException;

public class handler {
    private static final String DOCUMENT_ROOT = "/var/www/documents";

    public FileInputStream handleDownloadRequest(String userFilename) throws IOException {
        // SOURCE: CWE-022
        String path = DOCUMENT_ROOT + "/" + userFilename;
        return new sink().readFile(path);
    }
}
