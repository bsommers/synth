// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln089 {
    @GetMapping("/phase10/089")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-089
        String acc = raw;
        int i = 0;
        while (i < 1) {
            acc = acc + raw;
            i++;
        }
        String payload = "SELECT '" + acc + "'";
        return finish(payload);
    }
    private String finish(String value) throws Exception {
        // GOLD: CWE-089
        java.sql.DriverManager.getConnection("jdbc:h2:mem:test").createStatement().executeQuery(value);
        return value;
    }
}
