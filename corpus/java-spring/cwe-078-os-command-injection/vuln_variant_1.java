package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class PingController {
    @GetMapping("/ping")
    public String ping(@RequestParam String host) throws Exception {
        // GOLD: CWE-078
        Process proc = Runtime.getRuntime().exec("ping -c 1 " + host);
        return new String(proc.getInputStream().readAllBytes());
    }
}
