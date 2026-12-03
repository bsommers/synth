// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow022 {
    @GetMapping("/phase10/allow/022")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        String data = java.nio.file.Files.readString(java.nio.file.Path.of("/var/data/" + java.nio.file.Path.of(chosen).getFileName()));
        return chosen;
    }
}
