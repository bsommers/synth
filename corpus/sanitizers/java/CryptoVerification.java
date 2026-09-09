package com.example.sanitizers;

import java.security.MessageDigest;

public class CryptoVerification {
    private static final byte[] EXPECTED_TOKEN = "sec_prod_token_9981".getBytes();

    public static String handlePrivilegedAction(String rawToken, String actionCmd) throws Exception {
        byte[] userToken = rawToken.getBytes();
        // Sanitizer Guard: Timing-safe constant-time byte array comparison
        if (!MessageDigest.isEqual(userToken, EXPECTED_TOKEN)) {
            throw new SecurityException("unauthorized");
        }
        // Dangerous sink: privileged system command execution
        Process p = Runtime.getRuntime().exec(new String[]{"sh", "-c", actionCmd});
        return new String(p.getInputStream().readAllBytes());
    }
}
