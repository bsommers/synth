package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
public class SafeCalcController {
    private static final Map<String, java.util.function.BiFunction<Double, Double, Double>> OPS = Map.of(
        "add", Double::sum,
        "sub", (a, b) -> a - b
    );

    @GetMapping("/safe_calc")
    public String safeCalc(@RequestParam String op, @RequestParam double a, @RequestParam double b) {
        if (OPS.containsKey(op)) {
            return String.valueOf(OPS.get(op).apply(a, b));
        }
        return "unknown op";
    }
}
