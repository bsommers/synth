// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow078 {
    @GetMapping("/phase10/allow/078")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        Runtime.getRuntime().exec(new String[]{"ping", "-c", "1", "127.0.0.1"});
        return chosen;
    }
}
