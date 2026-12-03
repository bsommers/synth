// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln020 {
    @GetMapping("/phase10/020")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-020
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
        // GOLD: CWE-020
        int[] buf = new int[Integer.parseInt(value)];
        return value;
    }
}
