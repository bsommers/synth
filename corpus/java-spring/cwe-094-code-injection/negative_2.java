// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow094 {
    @GetMapping("/phase10/allow/094")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        new javax.script.ScriptEngineManager().getEngineByName("js").eval("1");
        return chosen;
    }
}
