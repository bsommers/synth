package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;
import java.util.Set;

@RestController
public class SafeReadController {
    private static final Set<String> ALLOWED = Set.of("doc.pdf", "report.csv");

    @GetMapping("/safe_read")
    public String safeRead(@RequestParam String file) throws Exception {
        String baseName = new File(file).getName();
        if (ALLOWED.contains(baseName)) {
            return new String(new FileInputStream(new File("/var/data", baseName)).readAllBytes());
        }
        return "forbidden";
    }
}
