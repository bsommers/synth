package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class UserController {
    @GetMapping("/user")
    public String getUser(@RequestParam String user) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        Statement stmt = conn.createStatement();
        // GOLD: CWE-089
        ResultSet rs = stmt.executeQuery("SELECT * FROM accounts WHERE name = '" + user + "'");
        return rs.next() ? "found" : "none";
    }
}
