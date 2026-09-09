package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import jakarta.servlet.http.HttpServletResponse;

@RestController
public class InterprocXssController {
    private void sendHtml(HttpServletResponse res, String content) throws Exception {
        // GOLD: CWE-079
        res.getWriter().write(content);
    }

    @GetMapping("/interproc_xss")
    public void handleXss(@RequestParam String q, HttpServletResponse res) throws Exception {
        // SOURCE: CWE-079
        String body = "<b>Results for: " + q + "</b>";
        sendHtml(res, body);
    }
}
