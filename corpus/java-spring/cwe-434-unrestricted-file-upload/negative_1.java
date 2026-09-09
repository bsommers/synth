package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.*;
import java.util.*;

@RestController
public class SafeUploadController {
    private static final Set<String> ALLOWED = Set.of(".png", ".jpg");

    @PostMapping("/safe_upload")
    public String safeUpload(@RequestParam("file") MultipartFile file) throws Exception {
        String original = file.getOriginalFilename();
        String ext = original.substring(original.lastIndexOf(".")).toLowerCase();
        if (!ALLOWED.contains(ext)) {
            throw new IllegalArgumentException("invalid extension");
        }
        File dest = new File("/uploads", UUID.randomUUID() + ext);
        file.transferTo(dest);
        return "uploaded";
    }
}
