package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.net.Socket;

@RestController
public class InterprocController {
    private void performConnect(int p) throws Exception {
        // GOLD: CWE-020
        new Socket("127.0.0.1", p).close();
    }

    @GetMapping("/interproc")
    public String entry(@RequestParam String port) throws Exception {
        // SOURCE: CWE-020
        int rawPort = Integer.parseInt(port);
        performConnect(rawPort);
        return "ok";
    }
}
