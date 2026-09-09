package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class InterprocSqlController {
    private ResultSet executeQuery(Connection conn, String sql) throws Exception {
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        return stmt.executeQuery(sql);
    }

    @GetMapping("/interproc_sql")
    public String handleSql(@RequestParam String u) throws Exception {
        // SOURCE: CWE-089
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        String sql = "SELECT * FROM records WHERE username = '" + u + "'";
        ResultSet rs = executeQuery(conn, sql);
        return rs.next() ? "found" : "none";
    }
}
