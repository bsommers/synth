package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.util.Set;

@RestController
public class SafeCheckController {
    private static final Set<String> ALLOWED = Set.of("status", "metrics", "health");

    @GetMapping("/check")
    public String check(@RequestParam String target) {
        if (ALLOWED.contains(target)) {
            return "safe: " + target;
        }
        return "rejected";
    }
}
