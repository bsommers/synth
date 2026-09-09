package com.example.sanitizers;

public class TypeCoercion {
    public static String handleRequest(String rawCountStr) throws Exception {
        // Sanitizer Guard: Type coercion converts untrusted string to integer
        int count = Integer.parseInt(rawCountStr);
        // Dangerous sink: system command execution
        Process p = Runtime.getRuntime().exec(new String[]{"sh", "-c", "echo " + count});
        return new String(p.getInputStream().readAllBytes());
    }
}
