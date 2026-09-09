package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.InetAddress;

@RestController
public class SafePingController {
    @GetMapping("/safe_ping")
    public String safePing(@RequestParam String host) throws Exception {
        InetAddress addr = InetAddress.getByName(host);
        Process p = new ProcessBuilder("ping", "-c", "1", addr.getHostAddress()).start();
        return new String(p.getInputStream().readAllBytes());
    }
}
