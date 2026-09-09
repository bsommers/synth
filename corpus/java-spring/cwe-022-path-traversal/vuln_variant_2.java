package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class DownloadController {
    @GetMapping("/download")
    public byte[] download(@RequestParam String path) throws Exception {
        File f = new File("/var/data", path);
        // GOLD: CWE-022
        return new FileInputStream(f).readAllBytes();
    }
}
