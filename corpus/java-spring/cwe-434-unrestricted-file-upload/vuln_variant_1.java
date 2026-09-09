package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.*;

@RestController
public class UploadController {
    @PostMapping("/upload")
    public String uploadFile(@RequestParam("file") MultipartFile file) throws Exception {
        File dest = new File("/uploads", file.getOriginalFilename());
        // GOLD: CWE-434
        file.transferTo(dest);
        return "uploaded";
    }
}
