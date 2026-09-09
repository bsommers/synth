package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class SearchController {
    @GetMapping("/search")
    public String search(@RequestParam String q) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        ResultSet rs = stmt.executeQuery("SELECT * FROM items WHERE desc LIKE '%" + q + "%'");
        return rs.next() ? "found" : "none";
    }
}
