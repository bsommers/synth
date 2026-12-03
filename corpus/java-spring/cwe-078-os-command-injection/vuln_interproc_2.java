// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln078 {
    @GetMapping("/phase10/078")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-078
        String acc = raw;
        int i = 0;
        while (i < 1) {
            acc = acc + raw;
            i++;
        }
        String payload = "ping -c 1 " + acc;
        return finish(payload);
    }
    private String finish(String value) throws Exception {
        // GOLD: CWE-078
        Runtime.getRuntime().exec(value);
        return value;
    }
}
