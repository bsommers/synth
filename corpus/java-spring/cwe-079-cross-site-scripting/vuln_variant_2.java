package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import jakarta.servlet.http.HttpServletResponse;

@RestController
public class ViewController {
    @GetMapping("/view")
    public void viewComment(@RequestParam String comment, HttpServletResponse response) throws Exception {
        response.setContentType("text/html");
        // GOLD: CWE-079
        response.getWriter().println("<p>" + comment + "</p>");
    }
}
