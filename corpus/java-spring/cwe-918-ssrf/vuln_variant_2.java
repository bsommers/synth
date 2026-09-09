package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.http.*;
import java.net.URI;

@RestController
public class ProxyController {
    @GetMapping("/proxy")
    public String proxy(@RequestParam String endpoint) throws Exception {
        HttpClient client = HttpClient.newHttpClient();
        // GOLD: CWE-918
        HttpRequest req = HttpRequest.newBuilder().uri(URI.create(endpoint)).build();
        return client.send(req, HttpResponse.BodyHandlers.ofString()).body();
    }
}
