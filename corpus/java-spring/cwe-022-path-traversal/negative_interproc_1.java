package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import java.io.*;

@RestController
public class SafeInterprocReadController {
    private byte[] loadFile(String path) throws Exception {
        return new FileInputStream(path).readAllBytes();
    }

    private byte[] sanitizeAndRead(String baseDir, String userInput) throws Exception {
        String safeName = new File(userInput).getName();
        if (safeName.isEmpty() || userInput.contains("..")) {
            throw new IllegalArgumentException("traversal detected");
        }
        File resolved = new File(baseDir, safeName).getCanonicalFile();
        return loadFile(resolved.getAbsolutePath());
    }

    @GetMapping("/safe_stream")
    public String handleSafe(@RequestParam String file) throws Exception {
        return new String(sanitizeAndRead("/var/data", file));
    }
}
