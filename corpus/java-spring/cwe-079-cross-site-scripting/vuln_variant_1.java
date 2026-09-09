package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import jakarta.servlet.http.HttpServletResponse;

@RestController
public class GreetController {
    @GetMapping("/greet")
    public void greet(@RequestParam String name, HttpServletResponse response) throws Exception {
        // GOLD: CWE-079
        response.getWriter().write("<h1>Hello " + name + "</h1>");
    }
}
