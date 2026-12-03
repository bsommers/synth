// phase10-generated
package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class Phase10Allow079 {
    @GetMapping("/phase10/allow/079")
    public String allow(@RequestParam String raw) throws Exception {
        String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";
        String page = "<div>" + org.springframework.web.util.HtmlUtils.htmlEscape(chosen) + "</div>";
        return chosen;
    }
}
