package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.URL;

@RestController
public class FetchController {
    @GetMapping("/fetch")
    public String fetchUrl(@RequestParam String url) throws Exception {
        // GOLD: CWE-918
        return new String(new URL(url).openStream().readAllBytes());
    }
}
