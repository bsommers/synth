import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.ObjectInputStream;

public class vuln_interproc_1 {
    public Object handleSessionCookie(byte[] untrustedBytes) throws IOException, ClassNotFoundException {
        // SOURCE: CWE-502
        return decodeSession(untrustedBytes);
    }

    private Object decodeSession(byte[] raw) throws IOException, ClassNotFoundException {
        return load(raw);
    }

    private Object load(byte[] raw) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        // GOLD: CWE-502
        return ois.readObject();
    }
}
