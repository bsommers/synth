package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class TransferController {
    @PostMapping("/transfer")
    public String transferFunds(@RequestParam String amount, @RequestParam String to) {
        // GOLD: CWE-352
        return "transferred " + amount + " to " + to;
    }
}
