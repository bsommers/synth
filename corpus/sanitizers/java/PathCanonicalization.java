package com.example.sanitizers;

import java.io.*;

public class PathCanonicalization {
    private static final String BASE_DIR = "/var/data";

    public static String handleRead(String rawRelpath) throws Exception {
        File base = new File(BASE_DIR).getCanonicalFile();
        File target = new File(base, rawRelpath).getCanonicalFile();
        // Sanitizer Guard: Canonicalization + boundary prefix check
        if (!target.getPath().startsWith(base.getPath() + File.separator)) {
            throw new SecurityException("path traversal detected");
        }
        // Dangerous sink: file read
        return new String(new FileInputStream(target).readAllBytes());
    }
}
