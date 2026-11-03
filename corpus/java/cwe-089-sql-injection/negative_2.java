import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Map;
import java.util.UUID;

public class negative_2 {
    private static final Map<String, String> SORT_COLUMNS = Map.of(
        "created", "created_at",
        "email", "email_address"
    );

    public ResultSet queryTenantUsers(Connection conn, String rawTenantId, String sortKey) throws SQLException {
        UUID tenantUuid = UUID.fromString(rawTenantId);
        String orderCol = SORT_COLUMNS.getOrDefault(sortKey, "created_at");
        String sql = "SELECT id, email_address FROM users WHERE tenant_id = ? ORDER BY " + orderCol + " DESC";
        PreparedStatement stmt = conn.prepareStatement(sql);
        stmt.setString(1, tenantUuid.toString());
        return stmt.executeQuery();
    }
}
