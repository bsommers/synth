import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Locale;
import java.util.Set;

public class negative_interproc_1 {
    private static final Set<String> ALLOWED = Set.of(".png", ".jpg", ".jpeg", ".gif");

    public void handleUploadRequest(String filename, byte[] content) throws IOException {
        checkAndStore(filename, content);
    }

    // Sanitizer lives here, one hop before the sink: a disallowed extension never reaches the write.
    private void checkAndStore(String filename, byte[] content) throws IOException {
        String safeName = new File(filename).getName();
        int dot = safeName.lastIndexOf('.');
        String ext = dot < 0 ? "" : safeName.substring(dot).toLowerCase(Locale.ROOT);
        if (!ALLOWED.contains(ext)) {
            throw new IllegalArgumentException("file type not permitted");
        }
        writeToDisk(new File("/var/www/uploads", safeName).getPath(), content);
    }

    private void writeToDisk(String path, byte[] content) throws IOException {
        try (FileOutputStream out = new FileOutputStream(path)) {
            out.write(content);
        }
    }
}
