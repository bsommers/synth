package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class SafeInterprocSqlController {
    private ResultSet executeQuery(Connection conn, String sql, String param) throws Exception {
        PreparedStatement ps = conn.prepareStatement(sql);
        ps.setString(1, param);
        return ps.executeQuery();
    }

    private ResultSet fetchRecord(Connection conn, String rawInput) throws Exception {
        return executeQuery(conn, "SELECT * FROM records WHERE username = ?", rawInput);
    }

    @GetMapping("/safe_sql")
    public String handleSafe(@RequestParam String u) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        ResultSet rs = fetchRecord(conn, u);
        return rs.next() ? "found" : "none";
    }
}
