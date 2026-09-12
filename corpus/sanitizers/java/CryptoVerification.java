package com.example.sanitizers;

import java.security.MessageDigest;
import java.util.Map;
import java.util.concurrent.Callable;

public class CryptoVerification {
    private static final byte[] EXPECTED_TOKEN = "sec_prod_token_9981".getBytes();

    private static final Map<String, Callable<String>> ALLOWED_ACTIONS = Map.of(
        "status", () -> {
            Process p = Runtime.getRuntime().exec(new String[]{"uptime"});
            return new String(p.getInputStream().readAllBytes());
        },
        "ping", () -> {
            Process p = Runtime.getRuntime().exec(new String[]{"echo", "pong"});
            return new String(p.getInputStream().readAllBytes());
        }
    );

    public static String handlePrivilegedAction(String rawToken, String actionCmd) throws Exception {
        byte[] userToken = rawToken.getBytes();
        // Sanitizer Guard: Timing-safe constant-time byte array comparison
        if (!MessageDigest.isEqual(userToken, EXPECTED_TOKEN)) {
            throw new SecurityException("unauthorized");
        }
        Callable<String> action = ALLOWED_ACTIONS.get(actionCmd);
        if (action == null) {
            throw new IllegalArgumentException("unknown action: " + actionCmd);
        }
        // Dangerous sink: privileged system command execution
        return action.call();
    }
}
