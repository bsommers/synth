// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln434 {
    @GetMapping("/phase10/434")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-434
        String acc = raw;
        int i = 0;
        while (i < 1) {
            acc = acc + raw;
            i++;
        }
        String payload = acc;
        return finish(payload);
    }
    private String finish(String value) throws Exception {
        // GOLD: CWE-434
        java.nio.file.Files.writeString(java.nio.file.Path.of(value), "x");
        return value;
    }
}
