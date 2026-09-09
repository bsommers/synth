package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.sql.*;

@RestController
public class SafeUserController {
    @GetMapping("/safe_user")
    public String safeUser(@RequestParam String user) throws Exception {
        Connection conn = DriverManager.getConnection("jdbc:h2:mem:test");
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM accounts WHERE name = ?");
        ps.setString(1, user);
        ResultSet rs = ps.executeQuery();
        return rs.next() ? "found" : "none";
    }
}
