package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class FilterController {
    @GetMapping("/filter")
    public String filter(@RequestParam String id) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        ResultSet rs = stmt.executeQuery("SELECT * FROM profiles WHERE id = " + id);
        return rs.next() ? "found" : "none";
    }
}
