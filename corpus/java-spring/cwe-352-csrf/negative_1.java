package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;

@RestController
public class SafeTransferController {
    private static final String VALID_TOKEN = "spring_csrf_secret_99";

    @PostMapping("/safe_transfer")
    public ResponseEntity<String> safeTransfer(@RequestParam String amount, @RequestParam String csrfToken) {
        if (!VALID_TOKEN.equals(csrfToken)) {
            return ResponseEntity.status(403).body("Invalid CSRF Token");
        }
        return ResponseEntity.ok("safely transferred " + amount);
    }
}
