// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow502 {
    @GetMapping("/phase10/allow/502")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        int n = chosen == null ? 0 : chosen.length();
        return chosen;
    }
}
