package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.Socket;

@RestController
public class SafeInterprocController {
    private void performConnect(int p) throws Exception {
        new Socket("127.0.0.1", p).close();
    }

    private void guardAndConnect(String rawPort) throws Exception {
        int p = Integer.parseInt(rawPort);
        if (p < 1024 || p > 65535) {
            throw new IllegalArgumentException("forbidden port");
        }
        performConnect(p);
    }

    @GetMapping("/safe_interproc")
    public String entry(@RequestParam String port) throws Exception {
        guardAndConnect(port);
        return "ok";
    }
}
