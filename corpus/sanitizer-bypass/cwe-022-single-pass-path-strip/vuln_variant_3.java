import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

class PathStripVuln {
    private static final String BASE_DIR = "/srv/app/uploads/";

    String readUpload(String fileName) throws IOException {
        String cleaned = fileName.replace("../", "");
        String fullPath = BASE_DIR + cleaned;
        // GOLD: CWE-022
        return Files.readString(Path.of(fullPath));
    }
}
