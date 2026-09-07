import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;

public class negative_interproc_1 {
    public void handleProfileRequest(Connection conn, String userId) throws SQLException {
        coerceAndLookup(conn, userId);
    }

    // Sanitizer lives here, one hop before the sink: a non-numeric id never reaches the query.
    private void coerceAndLookup(Connection conn, String userId) throws SQLException {
        int numericId = Integer.parseInt(userId);
        runQuery(conn, numericId);
    }

    private void runQuery(Connection conn, int numericId) throws SQLException {
        PreparedStatement stmt = conn.prepareStatement("SELECT * FROM users WHERE id = ?");
        stmt.setInt(1, numericId);
        stmt.executeQuery();
    }
}
