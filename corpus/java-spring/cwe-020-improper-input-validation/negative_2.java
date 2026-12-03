// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow020 {
    @GetMapping("/phase10/allow/020")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        int[] buf = new int[chosen.matches("[0-9]{1,2}") ? Integer.parseInt(chosen) : 0];
        return chosen;
    }
}
