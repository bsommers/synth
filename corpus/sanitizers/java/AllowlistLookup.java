package com.example.sanitizers;

import java.sql.*;
import java.util.Set;

public class AllowlistLookup {
    private static final Set<String> ALLOWED_TABLES = Set.of("users", "products", "orders");

    public static ResultSet handleQuery(Connection conn, String rawTable) throws Exception {
        // Sanitizer Guard: Strict allowlist lookup
        if (!ALLOWED_TABLES.contains(rawTable)) {
            throw new IllegalArgumentException("forbidden table");
        }
        Statement stmt = conn.createStatement();
        // Dangerous sink: dynamic query concatenation
        return stmt.executeQuery("SELECT * FROM " + rawTable);
    }
}
