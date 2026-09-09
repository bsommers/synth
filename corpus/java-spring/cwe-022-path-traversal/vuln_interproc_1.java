package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class InterprocReadController {
    private byte[] loadFile(String path) throws Exception {
        // GOLD: CWE-022
        return new FileInputStream(path).readAllBytes();
    }

    @GetMapping("/read_stream")
    public String handleRead(@RequestParam String file) throws Exception {
        // SOURCE: CWE-022
        String target = "/var/data/" + file;
        return new String(loadFile(target));
    }
}
