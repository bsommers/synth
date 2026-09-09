package com.example.controllers;

import org.springframework.web.bind.annotation.*;
import org.springframework.web.util.HtmlUtils;

@RestController
public class SafeGreetController {
    @GetMapping(value = "/safe_greet", produces = "text/html")
    public String safeGreet(@RequestParam String name) {
        String safeName = HtmlUtils.htmlEscape(name);
        return "<h1>Hello " + safeName + "</h1>";
    }
}
