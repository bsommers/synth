import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.security.MessageDigest;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

public class negative_interproc_1 {
    private static final byte[] SIGNING_KEY = "placeholder-not-a-real-key".getBytes();

    public Object handleSessionCookie(byte[] raw, byte[] signature)
            throws Exception {
        return verifyAndLoad(raw, signature);
    }

    // Sanitizer lives here, one hop before the sink: only bytes proven to be server-issued are
    // ever handed to the deserializer.
    private Object verifyAndLoad(byte[] raw, byte[] signature) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(SIGNING_KEY, "HmacSHA256"));
        if (!MessageDigest.isEqual(mac.doFinal(raw), signature)) {
            throw new SecurityException("session signature mismatch");
        }
        return load(raw);
    }

    private Object load(byte[] raw) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        return ois.readObject();
    }
}
