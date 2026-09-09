package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class SafeInterprocEvalController {
    private double runEval(double n) {
        return n * 2.0;
    }

    private double parseAndEval(String rawInput) {
        double n = Double.parseDouble(rawInput);
        return runEval(n);
    }

    @GetMapping("/safe_eval")
    public String handleSafe(@RequestParam String expression) {
        return String.valueOf(parseAndEval(expression));
    }
}
