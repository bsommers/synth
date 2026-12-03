// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow918 {
    @GetMapping("/phase10/allow/918")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        java.net.URI.create("https://example.test/health").toURL().openStream();
        return chosen;
    }
}
