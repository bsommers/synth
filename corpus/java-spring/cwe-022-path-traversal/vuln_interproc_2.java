// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln022 {
    @GetMapping("/phase10/022")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-022
        String acc = raw;
        int i = 0;
        while (i < 1) {
            acc = acc + raw;
            i++;
        }
        String payload = "/var/data/" + acc;
        return finish(payload);
    }
    private String finish(String value) throws Exception {
        // GOLD: CWE-022
        String data = java.nio.file.Files.readString(java.nio.file.Path.of(value));
        return value;
    }
}
