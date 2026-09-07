import java.io.IOException;
import java.io.InputStream;
import java.net.URI;

public class vuln_interproc_1 {
    public InputStream handlePreviewRequest(String userSuppliedUrl) throws IOException {
        // SOURCE: CWE-918
        return buildPreview(userSuppliedUrl);
    }

    private InputStream buildPreview(String target) throws IOException {
        return fetch(target);
    }

    private InputStream fetch(String url) throws IOException {
        // GOLD: CWE-918
        return URI.create(url).toURL().openStream();
    }
}
