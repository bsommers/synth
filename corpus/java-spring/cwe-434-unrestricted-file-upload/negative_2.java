// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow434 {
    @GetMapping("/phase10/allow/434")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        java.nio.file.Files.writeString(java.nio.file.Path.of("/var/uploads/" + java.nio.file.Path.of(chosen).getFileName()), "x");
        return chosen;
    }
}
