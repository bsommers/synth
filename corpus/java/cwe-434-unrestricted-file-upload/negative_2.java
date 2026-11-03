import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.UUID;

public class negative_2 {
    private static final byte[] PNG_MAGIC = new byte[] {(byte) 0x89, 0x50, 0x4E, 0x47};

    public Path storeVerifiedAvatar(Path uploadRoot, String originalFilename, byte[] content) throws IOException {
        if (originalFilename == null || !originalFilename.toLowerCase().endsWith(".png")) {
            throw new IllegalArgumentException("Only .png uploads are allowed");
        }
        if (content == null || content.length < PNG_MAGIC.length) {
            throw new IllegalArgumentException("Invalid PNG payload");
        }
        for (int i = 0; i < PNG_MAGIC.length; i++) {
            if (content[i] != PNG_MAGIC[i]) {
                throw new SecurityException("PNG magic header mismatch");
            }
        }
        Path safeTarget = uploadRoot.toAbsolutePath().normalize().resolve(UUID.randomUUID() + ".png");
        return Files.write(safeTarget, content);
    }
}
