package com.example.controllers;

import org.springframework.web.bind.annotation.*;

@RestController
public class InterprocCmdController {
    private Process executeShell(String cmdString) throws Exception {
        // GOLD: CWE-078
        return Runtime.getRuntime().exec(cmdString);
    }

    @GetMapping("/interproc_cmd")
    public String handleCmd(@RequestParam String target) throws Exception {
        // SOURCE: CWE-078
        String cmd = "ping -c 1 " + target;
        Process p = executeShell(cmd);
        return new String(p.getInputStream().readAllBytes());
    }
}
