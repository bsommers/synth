import java.sql.Connection;
import java.sql.SQLException;
import java.sql.Statement;

public class sink {
    // Receives an already-composed query, so this file alone looks unremarkable.
    public void runQuery(Connection conn, String query) throws SQLException {
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        stmt.executeQuery(query);
    }
}
