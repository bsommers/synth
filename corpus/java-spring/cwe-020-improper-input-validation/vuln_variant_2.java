package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.util.regex.Pattern;

@RestController
public class ValidateController {
    @GetMapping("/validate")
    public String validate(@RequestParam String target) {
        // GOLD: CWE-020
        if (Pattern.compile("^[a-z]+").matcher(target).find()) {
            return "valid: " + target;
        }
        return "invalid";
    }
}
