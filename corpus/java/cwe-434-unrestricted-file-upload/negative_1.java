import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Set;
import java.util.UUID;

public class negative_1 {
    private static final Set<String> ALLOWED_EXTENSIONS = Set.of(".png", ".jpg", ".jpeg", ".pdf");

    public void saveUpload(String uploadDir, String filename, byte[] content) throws IOException {
        int dotIndex = filename.lastIndexOf('.');
        if (dotIndex == -1) {
            throw new SecurityException("file type not allowed");
        }
        String ext = filename.substring(dotIndex).toLowerCase();
        if (!ALLOWED_EXTENSIONS.contains(ext)) {
            throw new SecurityException("file type not allowed");
        }
        String safeName = UUID.randomUUID().toString() + ext;
        File targetFile = new File(uploadDir, safeName);
        try (FileOutputStream out = new FileOutputStream(targetFile)) {
            out.write(content);
        }
    }
}
