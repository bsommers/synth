package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.URI;
import java.net.URL;
import java.util.Set;

@RestController
public class SafeFetchController {
    private static final Set<String> ALLOWED = Set.of("api.example.com", "weather.example.com");

    @GetMapping("/safe_fetch")
    public String safeFetch(@RequestParam String url) throws Exception {
        URI uri = URI.create(url);
        if ("https".equalsIgnoreCase(uri.getScheme()) && ALLOWED.contains(uri.getHost())) {
            return new String(uri.toURL().openStream().readAllBytes());
        }
        return "forbidden";
    }
}
