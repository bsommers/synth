// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow089 {
    @GetMapping("/phase10/allow/089")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        java.sql.DriverManager.getConnection("jdbc:h2:mem:test").prepareStatement("SELECT 1").execute();
        return chosen;
    }
}
