import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

public class vuln_interproc_1 {
    public FileInputStream handleDownloadRequest(String userFilename) throws IOException {
        // SOURCE: CWE-022
        return resolveAndRead("/var/www/documents", userFilename);
    }

    private FileInputStream resolveAndRead(String baseDir, String userFilename) throws IOException {
        return readFile(baseDir + "/" + userFilename);
    }

    private FileInputStream readFile(String path) throws IOException {
        // GOLD: CWE-022
        return new FileInputStream(new File(path));
    }
}
