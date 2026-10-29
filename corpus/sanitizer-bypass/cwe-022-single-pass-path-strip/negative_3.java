import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

class PathStripSafe {
    private static final Path BASE_DIR = Path.of("/srv/app/uploads").toAbsolutePath().normalize();

    String readUpload(String fileName) throws IOException {
        Path resolved = BASE_DIR.resolve(fileName).normalize();
        if (!resolved.startsWith(BASE_DIR)) {
            throw new SecurityException("path escapes upload directory");
        }
        return Files.readString(resolved);
    }
}
