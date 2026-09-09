package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.io.*;
import java.util.*;

@RestController
public class SafeInterprocUploadController {
    private void savePayload(File dest, MultipartFile file) throws Exception {
        file.transferTo(dest);
    }

    private void validateAndSave(MultipartFile file) throws Exception {
        String orig = file.getOriginalFilename();
        String ext = orig.substring(orig.lastIndexOf(".")).toLowerCase();
        if (!Set.of(".png", ".jpg").contains(ext)) {
            throw new IllegalArgumentException("invalid format");
        }
        File dest = new File("/uploads", UUID.randomUUID() + ext);
        savePayload(dest, file);
    }

    @PostMapping("/safe_upload_stream")
    public String handleSafe(@RequestParam("file") MultipartFile file) throws Exception {
        validateAndSave(file);
        return "ok";
    }
}
