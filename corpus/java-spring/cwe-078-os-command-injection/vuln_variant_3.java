package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class RunController {
    @GetMapping("/run")
    public String runScript(@RequestParam String arg) throws Exception {
        // GOLD: CWE-078
        Process p = Runtime.getRuntime().exec(new String[]{"sh", "-c", "echo " + arg});
        return new String(p.getInputStream().readAllBytes());
    }
}
