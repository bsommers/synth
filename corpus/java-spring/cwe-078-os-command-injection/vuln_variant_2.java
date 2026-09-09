package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class ExecController {
    @GetMapping("/exec")
    public String execCmd(@RequestParam String cmd) throws Exception {
        // GOLD: CWE-078
        Process p = new ProcessBuilder("sh", "-c", cmd).start();
        return new String(p.getInputStream().readAllBytes());
    }
}
