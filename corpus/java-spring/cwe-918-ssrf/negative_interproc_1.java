package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.URI;

@RestController
public class SafeInterprocSsrfController {
    private byte[] requestRemote(String uriTarget) throws Exception {
        return URI.create(uriTarget).toURL().openStream().readAllBytes();
    }

    private byte[] validateAndFetch(String userUrl) throws Exception {
        URI uri = URI.create(userUrl);
        if (!"https".equalsIgnoreCase(uri.getScheme()) || !"trusted.example.com".equals(uri.getHost())) {
            throw new IllegalArgumentException("untrusted host");
        }
        return requestRemote(userUrl);
    }

    @GetMapping("/safe_ssrf")
    public String handleSafe(@RequestParam String target) throws Exception {
        return new String(validateAndFetch(target));
    }
}
