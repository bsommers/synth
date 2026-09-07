import java.sql.Connection;
import java.sql.SQLException;
import java.sql.Statement;

public class vuln_interproc_1 {
    public void handleProfileRequest(Connection conn, String userId) throws SQLException {
        // SOURCE: CWE-089
        lookup(conn, userId);
    }

    private void lookup(Connection conn, String userId) throws SQLException {
        runQuery(conn, "SELECT * FROM users WHERE id = " + userId);
    }

    private void runQuery(Connection conn, String query) throws SQLException {
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        stmt.executeQuery(query);
    }
}
