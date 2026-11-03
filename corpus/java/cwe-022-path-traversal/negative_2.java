import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public class negative_2 {
    public void extractSafeZip(InputStream zipStream, Path targetDir) throws IOException {
        Path normalizedRoot = targetDir.toAbsolutePath().normalize();
        try (ZipInputStream zis = new ZipInputStream(zipStream)) {
            ZipEntry entry;
            while ((entry = zis.getNextEntry()) != null) {
                Path resolved = normalizedRoot.resolve(entry.getName()).normalize();
                if (!resolved.startsWith(normalizedRoot)) {
                    throw new SecurityException("Zip slip traversal blocked: " + entry.getName());
                }
                if (!entry.isDirectory()) {
                    Files.copy(zis, resolved);
                }
            }
        }
    }
}
