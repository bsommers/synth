import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;

class vuln_variant_1 {
    // GOLD: CWE-798
    private static final String HMAC_SIGNING_KEY = "hardcoded_hmac_signing_key_secret";

    public byte[] signMessage(byte[] data) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        SecretKeySpec keySpec = new SecretKeySpec(HMAC_SIGNING_KEY.getBytes(StandardCharsets.UTF_8), "HmacSHA256");
        mac.init(keySpec);
        return mac.doFinal(data);
    }
}
