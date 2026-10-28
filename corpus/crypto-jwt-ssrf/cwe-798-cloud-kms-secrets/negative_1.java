import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;

class negative_1 {
    public byte[] signMessageSafe(byte[] data) throws Exception {
        String secret = System.getenv("SIGNING_KEY");
        if (secret == null || secret.isEmpty()) {
            throw new IllegalStateException("SIGNING_KEY environment variable not set");
        }
        Mac mac = Mac.getInstance("HmacSHA256");
        SecretKeySpec keySpec = new SecretKeySpec(secret.getBytes(StandardCharsets.UTF_8), "HmacSHA256");
        mac.init(keySpec);
        return mac.doFinal(data);
    }
}
