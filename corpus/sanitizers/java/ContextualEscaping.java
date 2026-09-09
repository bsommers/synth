package com.example.sanitizers;

import org.springframework.web.util.HtmlUtils;

public class ContextualEscaping {
    public static String handleRender(String rawUsername) {
        // Sanitizer Guard: Contextual HTML entity escaping
        String safeName = HtmlUtils.htmlEscape(rawUsername);
        // Dangerous sink: raw HTML string composition
        return "<div>Welcome, " + safeName + "!</div>";
    }
}
