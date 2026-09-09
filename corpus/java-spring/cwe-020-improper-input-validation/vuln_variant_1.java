package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.Socket;

@RestController
public class ConnectController {
    @GetMapping("/connect")
    public String connect(@RequestParam String port) throws Exception {
        int p = Integer.parseInt(port);
        // GOLD: CWE-020
        new Socket("127.0.0.1", p).close();
        return "connected";
    }
}
