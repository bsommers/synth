import java.net.URI;
import java.util.Set;

public class negative_2 {
    private static final Set<String> SAFE_SCHEMES = Set.of("https", "http");

    public String renderSafeAnchor(String rawHref, String rawTitle) {
        URI uri = URI.create(rawHref.trim());
        String scheme = uri.getScheme();
        if (scheme == null || !SAFE_SCHEMES.contains(scheme.toLowerCase()) || uri.getHost() == null) {
            throw new IllegalArgumentException("Disallowed URI scheme");
        }
        String safeHref = escapeHtml(uri.toASCIIString());
        String safeTitle = escapeHtml(rawTitle);
        return "<a href=\"" + safeHref + "\" rel=\"noopener\">" + safeTitle + "</a>";
    }

    private static String escapeHtml(String s) {
        return s.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
                .replace("\"", "&quot;")
                .replace("'", "&#x27;");
    }
}
