// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln079 {
    @GetMapping("/phase10/079")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-079
        String acc = raw;
        int i = 0;
        while (i < 1) {
            acc = acc + raw;
            i++;
        }
        String payload = "<div>" + acc + "</div>";
        return finish(payload);
    }
    private String finish(String value) throws Exception {
        // GOLD: CWE-079
        String page = value;
        return value;
    }
}
