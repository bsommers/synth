// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Vuln094 {
    @GetMapping("/phase10/094")
    public String handle(@RequestParam String raw) throws Exception {
        // SOURCE: CWE-094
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
        // GOLD: CWE-094
        new javax.script.ScriptEngineManager().getEngineByName("js").eval(value);
        return value;
    }
}
