package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class SafeInterprocCmdController {
    private Process executeSafe(String[] cmdArray) throws Exception {
        return new ProcessBuilder(cmdArray).start();
    }

    private Process validateAndRun(String userInput) throws Exception {
        if (!userInput.matches("^[a-zA-Z0-9.-]+$")) {
            throw new IllegalArgumentException("invalid target");
        }
        return executeSafe(new String[]{"ping", "-c", "1", userInput});
    }

    @GetMapping("/safe_interproc_cmd")
    public String safeHandle(@RequestParam String target) throws Exception {
        Process p = validateAndRun(target);
        return new String(p.getInputStream().readAllBytes());
    }
}
