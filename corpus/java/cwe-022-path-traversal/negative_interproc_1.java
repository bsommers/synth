import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

public class negative_interproc_1 {
    private static final String DOCUMENT_ROOT = "/var/www/documents";

    public FileInputStream handleDownloadRequest(String userFilename) throws IOException {
        return stripAndRead(userFilename);
    }

    // Sanitizer lives here, one hop before the sink: any directory component is discarded, so the
    // path handed onward can only name a file directly inside the document root.
    private FileInputStream stripAndRead(String userFilename) throws IOException {
        String safeName = new File(userFilename).getName();
        return readFile(new File(DOCUMENT_ROOT, safeName).getPath());
    }

    private FileInputStream readFile(String path) throws IOException {
        return new FileInputStream(new File(path));
    }
}
