package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.URL;

@RestController
public class InterprocSsrfController {
    private byte[] requestRemote(String uriTarget) throws Exception {
        // GOLD: CWE-918
        return new URL(uriTarget).openStream().readAllBytes();
    }

    @GetMapping("/interproc_ssrf")
    public String handleSsrf(@RequestParam String target) throws Exception {
        // SOURCE: CWE-918
        return new String(requestRemote(target));
    }
}
