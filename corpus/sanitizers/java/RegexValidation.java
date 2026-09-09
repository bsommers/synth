package com.example.sanitizers;

public class RegexValidation {
    public static String handlePing(String rawHost) throws Exception {
        // Sanitizer Guard: Strict anchored regex match
        if (!rawHost.matches("^[a-zA-Z0-9.-]+$")) {
            throw new IllegalArgumentException("invalid host format");
        }
        // Dangerous sink: shell execution
        Process p = new ProcessBuilder("sh", "-c", "ping -c 1 " + rawHost).start();
        return new String(p.getInputStream().readAllBytes());
    }
}
