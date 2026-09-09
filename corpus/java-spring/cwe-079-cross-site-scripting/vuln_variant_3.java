package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class RawController {
    @GetMapping(value = "/raw", produces = "text/html")
    public String rawEcho(@RequestParam String msg) {
        // GOLD: CWE-079
        return "<div>" + msg + "</div>";
    }
}
