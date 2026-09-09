package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.util.HtmlUtils;
import jakarta.servlet.http.HttpServletResponse;

@RestController
public class SafeInterprocXssController {
    private void sendHtml(HttpServletResponse res, String content) throws Exception {
        res.getWriter().write(content);
    }

    private void sanitizeAndRender(HttpServletResponse res, String rawText) throws Exception {
        String escaped = HtmlUtils.htmlEscape(rawText);
        sendHtml(res, "<b>Results for: " + escaped + "</b>");
    }

    @GetMapping("/safe_xss")
    public void handleSafe(@RequestParam String q, HttpServletResponse res) throws Exception {
        sanitizeAndRender(res, q);
    }
}
