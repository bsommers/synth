import java.sql.Connection;
import java.sql.SQLException;

public class handler {
    // The tainted query is composed here and leaves for another class file.
    public void handleProfileRequest(Connection conn, String userId) throws SQLException {
        // SOURCE: CWE-089
        String query = "SELECT * FROM users WHERE id = " + userId;
        new sink().runQuery(conn, query);
    }
}
