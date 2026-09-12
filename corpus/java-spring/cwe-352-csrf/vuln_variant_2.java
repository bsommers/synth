package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
class UpdateEmailController {
    @PostMapping("/update_email")
    public String updateEmail(@RequestParam String email) {
        // GOLD: CWE-352
        return "email updated to " + email;
    }
}
