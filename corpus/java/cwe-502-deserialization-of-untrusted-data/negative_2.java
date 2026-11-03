import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.ObjectInputFilter;
import java.io.ObjectInputStream;

public class negative_2 {
    public Object deserializeAllowlistedMetric(byte[] rawBytes) throws IOException, ClassNotFoundException {
        try (ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(rawBytes))) {
            ObjectInputFilter strictFilter = ObjectInputFilter.Config.createFilter(
                "maxdepth=2;maxarray=16;java.lang.Integer;java.lang.Long;!*"
            );
            ois.setObjectInputFilter(strictFilter);
            return ois.readObject();
        }
    }
}
