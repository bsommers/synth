package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.*;

@RestController
public class InterprocUploadController {
    private void savePayload(File dest, MultipartFile file) throws Exception {
        // GOLD: CWE-434
        file.transferTo(dest);
    }

    @PostMapping("/interproc_upload")
    public String handleUpload(@RequestParam("file") MultipartFile file) throws Exception {
        // SOURCE: CWE-434
        File dest = new File("/uploads", file.getOriginalFilename());
        savePayload(dest, file);
        return "ok";
    }
}
