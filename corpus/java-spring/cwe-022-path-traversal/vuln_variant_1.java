package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class ReadFileController {
    @GetMapping("/read")
    public String readFile(@RequestParam String file) throws Exception {
        // GOLD: CWE-022
        return new String(new FileInputStream("/var/data/" + file).readAllBytes());
    }
}
